import array, json, os, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
M64 = (1 << 64) - 1
M32 = 0xFFFFFFFF
HI32 = 0xFFFFFFFF00000000
K_ENC = 0x5c44c60d
IR = None


def _ir():
    global IR
    if IR is None:
        IR = {int(k): v for k, v in json.load(open(os.path.join(DATA, "r5_vm_ir.json"))).items()}
    return IR


_RAW = open(os.path.join(DATA, "r5_dataimg.bin"), "rb").read()
_IDX = json.load(open(os.path.join(DATA, "r5_dataimg.json")))["segments"]
IMG_SEGS = [(b, _RAW[o:o + l]) for b, l, o in _IDX]
VA = 0x40200000
RBP = 0x30100000
RBP_LO = RBP - 0x2000
SIZES = [
    "198", "548", "d80", "50", "d50", "dc8", "d18", "e10", "d88", "e38",
    "e88", "ea8", "e40", "da8", "e08", "dd0", "e60", "d48", "d20", "d30",
    "db8", "e00", "d68", "de0", "e18", "eb0", "e98", "e20", "dd8", "d40",
    "d70", "e30", "e90", "e78", "d90", "df8", "d08", "e28", "da0", "dc0",
]
SLOT = {n: 0x40800000 + 0x8000 * (i + 1) for i, n in enumerate(SIZES)}
SLOTBASE = 0x40800000
SLOTEND = SLOTBASE + 0x8000 * (len(SIZES) + 1)
VEND = VA + 0x1262 * 4
HEAP_BASE = 0x42000000
R64 = ["rax", "rbx", "rcx", "rdx", "rsi", "rdi", "rbp", "rsp", "r8", "r9", "r10", "r11", "r12", "r13", "r14", "r15"]
R32 = {
    "eax": "rax", "ebx": "rbx", "ecx": "rcx", "edx": "rdx", "esi": "rsi", "edi": "rdi", "ebp": "rbp", "esp": "rsp",
    "r8d": "r8", "r9d": "r9", "r10d": "r10", "r11d": "r11", "r12d": "r12", "r13d": "r13", "r14d": "r14", "r15d": "r15",
}
R16 = {"ax": "rax", "bx": "rbx", "cx": "rcx", "dx": "rdx", "si": "rsi", "di": "rdi"}
R8 = {"al": "rax", "bl": "rbx", "cl": "rcx", "dl": "rdx", "sil": "rsi", "dil": "rdi"}
for _i in range(8, 16):
    R8["r%db" % _i] = "r%d" % _i
    R16["r%dw" % _i] = "r%d" % _i

_IS_LE = sys.byteorder == "little"
_RO_CACHE = {}
_STRUCT_I = struct.Struct("<I")
_STRUCT_Q = struct.Struct("<Q")
R64_IDX = {k: i for i, k in enumerate(R64)}
_RO_TUP_CACHE = {}
_RO_VIEW_CACHE = {}


def _seg_tuples(seg):
    key = id(seg)
    cached = _RO_TUP_CACHE.get(key)
    if cached is not None:
        return cached
    n = len(seg) >> 2
    u32 = struct.unpack(f"<{n}I", seg)
    i32 = struct.unpack(f"<{n}i", seg)
    res = (u32, i32)
    _RO_TUP_CACHE[key] = res
    return res



def _build_ro_entries(img_segs):
    key = tuple((b, id(seg)) for b, seg in img_segs)
    cached = _RO_CACHE.get(key)
    if cached is not None:
        return cached
    entries = []
    for b, seg in img_segs:
        e = b + len(seg)
        if (len(seg) & 3) == 0:
            u32 = array.array("I")
            u32.frombytes(seg)
            if not _IS_LE:
                u32.byteswap()
        else:
            u32 = None
        entries.append((b, e, seg, u32))
    # Order hottest segments first (0xc0000 for audio, 0x148680 for text, then largest)
    def _prio(item):
        b, e, seg, _ = item
        if b == 0xC0000 or b == 0x148680:
            return (0, -len(seg))
        if b == 0x0 or b == 0x10BCA0:
            return (1, -len(seg))
        return (2, -len(seg))
    entries.sort(key=_prio)
    res = tuple(entries)
    _RO_CACHE[key] = res
    return res


def norm(r):
    return R32.get(r) or R16.get(r) or R8.get(r) or r


def rsize(r):
    if r in R8:
        return 1
    if r in R16:
        return 2
    if r in R32:
        return 4
    return 8


class VM:
    def __init__(self, *, vreg_len=0x1262, img_segs=None, globals_init=None):
        self.regs = {k: 0 for k in R64}
        self.rl = [0] * 16
        self.vreg = [0] * vreg_len
        self.vend = VA + vreg_len * 4
        self.img_segs = IMG_SEGS if img_segs is None else img_segs
        self.slots = {n: bytearray(0x8000) for n in SIZES}
        self.slot_list = [self.slots[n] for n in SIZES]
        self.frame = {}
        self.heap = {}
        self.heap_ptr = HEAP_BASE
        self.rk = {}
        self.zero = bytearray(0x20000)
        self.globals = (
            dict(globals_init)
            if globals_init is not None
            else {
                0x7110A8: 0x924170E1,
                0x711068: 0x50000000,
                0x711A90: 0,
                0x711A98: (0x50000000 ^ 0x706EF8FBC44DB258),
            }
        )
        self.cmp = (0, 0)
        self.cf = 0
        entries = _build_ro_entries(self.img_segs)
        gkeys = self.globals.keys()
        fast = []
        slow = []
        for item in entries:
            b, e, _, _ = item
            if any(b <= g < e for g in gkeys):
                slow.append(item)
            else:
                fast.append(item)
        self._ro_fast = tuple(fast)
        self._ro_slow = tuple(slow)
        self._ro_hi = max((e for _, e, _, _ in fast), default=0)


    def sync_to_rl(self):
        regs = self.regs
        self.rl = [regs[k] for k in R64]
        return self.rl

    def sync_from_rl(self):
        rl = self.rl
        regs = self.regs
        for i, k in enumerate(R64):
            regs[k] = rl[i]

    def ro_view(self, base):
        for b, e, seg, _ in self._ro_fast:
            if b <= base < e and ((base - b) & 3) == 0:
                key = (id(seg), base - b)
                cached = _RO_VIEW_CACHE.get(key)
                if cached is not None:
                    return cached
                u32, i32 = _seg_tuples(seg)
                w = (base - b) >> 2
                vu = u32 if w == 0 else u32[w:]
                vi = i32 if w == 0 else i32[w:]
                res = (vu, vi, len(vu))
                _RO_VIEW_CACHE[key] = res
                return res
        return None

    def get(self, r):
        v = self.regs.get(norm(r), 0)
        if r in R8:
            return v & 0xFF
        if r in R16:
            return v & 0xFFFF
        if r in R32:
            return v & M32
        return v & M64

    def setr(self, r, val):
        n = norm(r)
        if r in R8:
            self.regs[n] = (self.regs.get(n, 0) & ~0xFF) | (val & 0xFF)
        elif r in R16:
            self.regs[n] = (self.regs.get(n, 0) & ~0xFFFF) | (val & 0xFFFF)
        elif r in R32:
            self.regs[n] = val & M32
        else:
            self.regs[n] = val & M64

    def src(self, op, size):
        if op[0] == "r":
            return self.get(op[1])
        if op[0] == "i":
            return op[1]
        return self.rdmem(self.a(op), size)

    def rdmem(self, addr, size):
        if addr < self._ro_hi:
            for b, e, seg, u32 in self._ro_fast:
                if b <= addr < e:
                    off = addr - b
                    if size == 4 and not (off & 3) and u32 is not None:
                        return u32[off >> 2]
                    if size == 1:
                        return seg[off]
                    sl = seg[off:off + size]
                    if len(sl) < size:
                        sl = sl.ljust(size, b"\x00")
                    return int.from_bytes(sl, "little")
        if VA <= addr < self.vend:
            if size == 4 and not (addr & 3):
                return self.vreg[(addr - VA) >> 2]
            i = (addr - VA) >> 2
            sh = (addr & 3) << 3
            if size == 1:
                return (self.vreg[i] >> sh) & 0xFF
            return (self.vreg[i] >> sh) & ((1 << (size << 3)) - 1)
        if RBP_LO <= addr < RBP:
            v = self.frame.get(RBP - addr, 0)
            if size == 8:
                return v
            if size == 4:
                return v & M32
            if size == 1:
                return v & 0xFF
            return v & ((1 << (size << 3)) - 1)
        if addr in self.globals:
            return self.globals[addr] & ((1 << (size << 3)) - 1)
        if SLOTBASE <= addr < SLOTEND:
            q = (addr - SLOTBASE) >> 15
            b = self.slot_list[q - 1]
            off = (addr - SLOTBASE) & 0x7FFF
            if size == 1:
                return b[off]
            if size == 4:
                return _STRUCT_I.unpack_from(b, off)[0]
            if size == 8:
                return _STRUCT_Q.unpack_from(b, off)[0]
            return int.from_bytes(b[off:off + size], "little")
        if 0x50000000 <= addr < 0x50020000:
            o = addr - 0x50000000
            if size == 1:
                return self.zero[o]
            if size == 4:
                return _STRUCT_I.unpack_from(self.zero, o)[0]
            return int.from_bytes(self.zero[o:o + size], "little")
        for hb, blk in self.heap.items():
            if hb <= addr < hb + len(blk):
                off = addr - hb
                if size == 4 and off + 4 <= len(blk):
                    return _STRUCT_I.unpack_from(blk, off)[0]
                if size == 1:
                    return blk[off]
                sl = blk[off:off + size]
                if len(sl) < size:
                    sl = sl.ljust(size, b"\x00")
                return int.from_bytes(sl, "little")
        for b, e, seg, u32 in self._ro_slow:
            if b <= addr < e:
                off = addr - b
                if size == 4 and not (off & 3) and u32 is not None:
                    return u32[off >> 2]
                sl = seg[off:off + size]
                if len(sl) < size:
                    sl = sl.ljust(size, b"\x00")
                return int.from_bytes(sl, "little")
        return 0

    def wrmem(self, addr, size, val):
        if VA <= addr < self.vend:
            if size == 4 and not (addr & 3):
                self.vreg[(addr - VA) >> 2] = val & M32
                return
            val &= (1 << (size << 3)) - 1
            i = (addr - VA) >> 2
            sh = (addr & 3) << 3
            mask = ((1 << (size << 3)) - 1) << sh
            self.vreg[i] = (self.vreg[i] & ~mask) | (val << sh)
            return
        if RBP_LO <= addr < RBP:
            o = RBP - addr
            if size == 8:
                self.frame[o] = val & M64
                return
            if size == 4:
                self.frame[o] = (self.frame.get(o, 0) & HI32) | (val & M32)
                return
            m = (1 << (size << 3)) - 1
            self.frame[o] = (self.frame.get(o, 0) & ~m) | (val & m)
            return
        if addr in self.globals:
            self.globals[addr] = val & ((1 << (size << 3)) - 1)
            return
        val &= (1 << (size << 3)) - 1
        if SLOTBASE <= addr < SLOTEND:
            q = (addr - SLOTBASE) >> 15
            b = self.slot_list[q - 1]
            off = (addr - SLOTBASE) & 0x7FFF
            if size == 1:
                b[off] = val
            elif size == 4:
                _STRUCT_I.pack_into(b, off, val)
            elif size == 8:
                _STRUCT_Q.pack_into(b, off, val)
            else:
                b[off:off + size] = val.to_bytes(size, "little")
            return
        if 0x50000000 <= addr < 0x50020000:
            o = addr - 0x50000000
            self.zero[o:o + size] = val.to_bytes(size, "little")
            return
        for hb, blk in self.heap.items():
            if hb <= addr < hb + len(blk):
                off = addr - hb
                if size == 4 and off + 4 <= len(blk):
                    _STRUCT_I.pack_into(blk, off, val)
                elif size == 1:
                    blk[off] = val
                else:
                    blk[off:off + size] = val.to_bytes(size, "little")
                return

    def a(self, op):
        _, base, idx, scale, disp = op
        v = disp
        if base:
            v += self.regs.get(base, 0)
        if idx:
            v += self.regs.get(idx, 0) * scale
        return v & M64

    def alloc(self, size):
        size = max(16, (size + 15) & ~15)
        p = self.heap_ptr
        self.heap_ptr += size
        self.heap[p] = bytearray(size)
        return p

    def step(self, rip):
        ins = (IR if IR is not None else _ir()).get(rip)
        if ins is None:
            raise RuntimeError("no IR at 0x%x" % rip)
        m = ins["m"]
        o = ins["o"]
        nxt = rip + ins["s"]
        R = self.regs
        if m in ("mov", "movabs"):
            d, s_ = o[0], o[1]
            if d[0] == "r":
                if s_[0] == "r":
                    val = self.get(s_[1])
                elif s_[0] == "i":
                    val = s_[1]
                else:
                    val = self.rdmem(self.a(s_), rsize(d[1]))
                self.setr(d[1], val)
            else:
                if s_[0] == "r":
                    val = self.get(s_[1])
                    sz = rsize(s_[1])
                elif s_[0] == "i":
                    val = s_[1]
                    sz = 4
                else:
                    sz = 8
                    val = self.rdmem(self.a(s_), 8)
                self.wrmem(self.a(d), sz, val)
        elif m == "movzx":
            d, s_ = o[0], o[1]
            v = self.get(s_[1]) if s_[0] == "r" else self.rdmem(self.a(s_), 1)
            msk = (1 << (8 * rsize(s_[1]))) - 1 if s_[0] == "r" else 0xFF
            self.setr(d[1], v & msk)
        elif m == "movsxd":
            d, s_ = o[0], o[1]
            v = self.get(s_[1]) if s_[0] == "r" else self.rdmem(self.a(s_), 4)
            if v & 0x80000000:
                v -= 1 << 32
            self.setr(d[1], v & M64)
        elif m == "cdqe":
            v = self.get("eax")
            R["rax"] = v if v < 0x80000000 else (v - (1 << 32)) & M64
        elif m == "cwde":
            v = self.get("ax")
            R["rax"] = v if v < 0x8000 else (v - (1 << 16)) & M64
        elif m == "lea":
            self.setr(o[0][1], self.a(o[1]))
        elif m == "imul" and len(o) == 3:
            a = self.get(o[1][1]) if o[1][0] == "r" else o[1][1]
            b = self.get(o[2][1]) if o[2][0] == "r" else (o[2][1] if o[2][0] == "i" else self.rdmem(self.a(o[2]), 4))
            self.setr(o[0][1], a * b)
        elif m == "imul":
            d = o[0]
            sz = rsize(d[1]) if d[0] == "r" else 4
            if len(o) == 3:
                a = self.src(o[1], sz)
                b = self.src(o[2], sz)
            else:
                a = self.get(d[1]) if d[0] == "r" else self.rdmem(self.a(d), 4)
                b = self.src(o[1], sz)
            self.setr(d[1], a * b)
        elif m in ("xor", "and", "or", "add", "sub"):
            d = o[0]
            sz = rsize(d[1]) if d[0] == "r" else 4
            a = self.get(d[1]) if d[0] == "r" else self.rdmem(self.a(d), 4)
            b = self.src(o[1], sz)
            r = {"xor": a ^ b, "and": a & b, "or": a | b, "add": a + b, "sub": a - b}[m]
            self.setr(d[1], r)
            self.cf = 0
        elif m == "shr":
            d, s_ = o[0], o[1]
            a = self.get(d[1])
            b = self.src(s_, rsize(d[1]) if d[1] in R32 else 8)
            self.setr(d[1], a >> (b & ((rsize(d[1]) * 8) - 1)))
        elif m == "shl":
            d, s_ = o[0], o[1]
            a = self.get(d[1])
            b = self.src(s_, rsize(d[1]) if d[1] in R32 else 8)
            self.setr(d[1], a << (b & ((rsize(d[1]) * 8) - 1)))
        elif m == "neg":
            self.setr(o[0][1], -self.get(o[0][1]))
        elif m == "not":
            self.setr(o[0][1], ~self.get(o[0][1]))
        elif m == "cmp":
            a = self.src(o[0], rsize(o[1][1]) if o[1][0] == "r" else 4)
            b = self.src(o[1], rsize(o[0][1]) if o[0][0] == "r" else 4)
            sz = rsize(o[0][1]) if o[0][0] == "r" else (rsize(o[1][1]) if o[1][0] == "r" else 4)
            bits = sz * 8
            mask = (1 << bits) - 1
            a &= mask
            b &= mask
            self.cf = 1 if a < b else 0
            sa = a - (1 << bits) if a & (1 << (bits - 1)) else a
            sb = b - (1 << bits) if b & (1 << (bits - 1)) else b
            self.cmp = (sa, sb)
        elif m in ("sete", "setne", "setg", "setl", "seta", "setb", "setge", "setle"):
            sa, sb = self.cmp
            v = {
                "sete": sa == sb, "setne": sa != sb, "setg": sa > sb, "setl": sa < sb,
                "seta": (self.cf == 0 and sa != sb), "setb": self.cf == 1, "setge": sa >= sb, "setle": sa <= sb,
            }[m]
            self.setr(o[0][1], 1 if v else 0)
        elif m == "sbb":
            d, s_ = o[0], o[1]
            a = self.get(d[1])
            b = self.src(s_, rsize(d[1]))
            r = (a - b - self.cf) & M64
            self.cf = 1 if a < (b + self.cf) else 0
            self.setr(d[1], r)
        elif m == "test":
            a = self.src(o[0], 4)
            b = self.src(o[1], 4)
            self.cf = 0
            self.cmp = (0 if (a & b) else 1, 0)
        elif m in ("shld", "shrd"):
            d, s_ = o[0], o[1]
            a = self.get(d[1])
            b = self.src(s_, 4)
            c = self.src(o[2], 1)
            bits = 32 if d[1] in R32 else 64
            c &= bits - 1
            r = a if c == 0 else (((a << c) | (b >> (bits - c))) if m == "shld" else ((a >> c) | (b << (bits - c))))
            self.setr(d[1], r & ((1 << bits) - 1))
        elif m in ("rol", "ror"):
            d, s_ = o[0], o[1]
            sz = rsize(d[1]) if d[0] == "r" else 4
            bits = sz * 8
            mask = (1 << bits) - 1
            a = self.get(d[1]) & mask
            c = self.src(s_, 1) & (bits - 1)
            r = a if c == 0 else ((((a << c) | (a >> (bits - c))) if m == "rol" else ((a >> c) | (a << (bits - c)))) & mask)
            self.setr(d[1], r)
        elif m in ("div", "idiv"):
            d = o[0]
            sz = rsize(d[1]) if d[0] == "r" else 4
            bits = sz * 8
            mask = (1 << bits) - 1
            divisor = self.src(d, sz) & mask
            if divisor == 0:
                raise RuntimeError("div by zero at 0x%x" % rip)
            dividend = ((R["rdx"] & mask) << bits) | (R["rax"] & mask)
            q = dividend // divisor
            rmd = dividend % divisor
            self.setr("rax", q & mask)
            self.setr("rdx", rmd & mask)
        elif m.startswith("cmov"):
            sa, sb = self.cmp
            cf = self.cf
            cc = m[4:]
            cond = {
                "e": sa == sb, "ne": sa != sb, "g": sa > sb, "l": sa < sb, "ge": sa >= sb, "le": sa <= sb,
                "a": (cf == 0 and sa != sb), "b": cf == 1, "be": (cf == 1 or sa == sb), "ae": cf == 0,
            }.get(cc, False)
            if cond:
                self.setr(o[0][1], self.src(o[1], rsize(o[0][1]) if o[0][1] in R32 else 8))
        elif m == "inc":
            self.setr(o[0][1], self.get(o[0][1]) + 1)
        elif m == "dec":
            self.setr(o[0][1], self.get(o[0][1]) - 1)
        elif m == "jmp":
            t = o[0]
            if t[0] == "i":
                nxt = t[1]
            else:
                nxt = self.regs.get(norm(t[1]), 0)
        elif m.startswith("j") and m not in ("jmp",):
            sa, sb = self.cmp
            cond = {
                "je": sa == sb, "jne": sa != sb, "jg": sa > sb, "jl": sa < sb, "jge": sa >= sb, "jle": sa <= sb,
                "ja": self.cf == 0 and sa != sb, "jb": self.cf == 1, "jbe": self.cf == 1 or sa == sb, "jae": self.cf == 0,
            }[m[1:]] if m[1:] in ("e", "ne", "g", "l", "ge", "le", "a", "b", "be", "ae") else False
            if cond:
                nxt = o[0][1]
        elif m == "call":
            t = o[0][1]
            R["rsp"] = (R["rsp"] - 8) & M64
            self.wrmem(R["rsp"], 8, nxt)
            if t == 0x6FFE40:
                R["rax"] = self.alloc(self.get("rdi"))
            elif t == 0x6FFE50:
                pass
            else:
                nxt = t
        elif m == "ret":
            nxt = self.rdmem(R["rsp"], 8)
            R["rsp"] = (R["rsp"] + 8) & M64
        elif m == "push":
            R["rsp"] = (R["rsp"] - 8) & M64
            self.wrmem(R["rsp"], 8, self.get(o[0][1]) if o[0][0] == "r" else o[0][1])
        elif m == "pop":
            self.setr(o[0][1], self.rdmem(R["rsp"], 8))
            R["rsp"] = (R["rsp"] + 8) & M64
        elif m in ("nop", "cld", "nopl", "endbr64"):
            pass
        else:
            raise RuntimeError("unhandled mnemonic %s at 0x%x" % (m, rip))
        return nxt & M64
