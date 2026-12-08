"""Classic video track: sinf2 -> d98 through the custom bytecode VM.

The instruction stream and the two runtime .rodata tables ship as static
exports under rinha/data, so this module never opens the shared library at run
time. USE_STATIC = False is only for re-deriving those exports from a local
library checkout.
"""
import os
import struct
from collections import Counter

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
_DATA = os.path.join(_HERE, "..", "data")
STATIC_INSNS = os.path.join(_DATA, "r54_vm_insns.bin")
STATIC_VREGINIT = os.path.join(_DATA, "r54_vm_vreginit.bin")
# When the static instruction table and register init are exported, the
# shared library is never opened.
USE_STATIC = True
SO_PATH = os.path.join(_ROOT, "artifacts", "libs", "libCoreFP.so")
if USE_STATIC:
    SO = b""
else:
    with open(SO_PATH, "rb") as f:
        SO = f.read()

# The two .rodata regions needed at run time; no library dependency once exported.
if USE_STATIC:
    TBL_A = open(os.path.join(_DATA, "r54_vm_ro_14a630.bin"), "rb").read()
    TBL_B = open(os.path.join(_DATA, "r54_vm_ro_277890.bin"), "rb").read()
else:
    TBL_A = SO[0x14a630:0x14a630 + 0x9858 * 4]
    TBL_B = SO[0x277890:0x277890 + 0x20000]

MASK32 = 0xFFFFFFFF
K_ENC = 0x5c44c60d

def decode_vreg_init():
    if USE_STATIC:
        with open(STATIC_VREGINIT, "rb") as f:
            return list(struct.unpack("<4680I", f.read()))
    vreg = []
    for rsi in range(0x1248):
        ecx = (rsi ^ 3) & MASK32
        ebx = ecx & 0x67e75b37
        edx = ((rsi & 0x02650214) ^ ebx) & MASK32
        edx = (-((edx + edx) & MASK32)) & MASK32
        ecx = ((ecx + edx + 0x65825923) & MASK32) ^ 0x65825923
        edx = ((ecx * 0x6aab) & MASK32) ^ 0x7ff7e7f7
        ecx2 = ((ecx * 0xd556) & MASK32) & 0xffefcfee
        ecx = (ecx2 + edx + 0xb7d39a01) & MASK32
        q = (ecx * 0x35c5ebbb) >> 0x2d
        idx = (ecx - q * 0x9858) & MASK32
        eax = struct.unpack_from("<I", TBL_A, idx * 4)[0]
        val = eax ^ 0xa1782480
        vreg.append(val ^ K_ENC)
    # 0x5614a4: vreg[0xe94] = 320
    vreg[0xe94] = 320
    return vreg

def fetch_insn(pc):
    r13d = pc ^ K_ENC
    eax = (r13d ^ 0x5c44c601) & MASK32
    ecx = ((eax * 0x6aab) - (((eax * 0xd556) & MASK32) & 0xb8898c1a) + K_ENC) & MASK32
    ecx ^= K_ENC
    q = (ecx * 0x35c5ebbb) >> 0x2d
    idx0 = (ecx - q * 0x9858) & MASK32
    w0 = struct.unpack_from("<I", SO, 0x14a630 + idx0 * 4)[0] ^ r13d
    eax = ((w0 & 0xFFFF) ^ 0x7cbf6e8d) & MASK32
    r8 = (((((w0 + w0) & 0x1dffe) ^ 0x102e4) + eax) + 0x83401001) & MASK32
    eax = ((w0 >> 16) ^ 0xd6feaad0) & MASK32
    c2 = ((((w0 >> 15) & 0xfdfa) ^ 0xa85a) + eax) & MASK32
    a2 = (c2 + c2 + 0x206) & 0xffffda22
    r9d = (c2 - a2 + 0xffffc5de) & MASK32
    op = r9d & 0xFFFF
    if op >= 0x8000: op -= 0x10000

    idx1 = ((((pc + 1) ^ 0xc) * 0x6aab) & MASK32) % 0x9858
    raw1 = struct.unpack_from("<I", SO, 0x14a630 + idx1 * 4)[0] ^ (pc + 1)
    s1 = ((raw1 >> 16) ^ 0x8869) & 0xFFFF
    s2 = ((raw1 & 0xFFFF) ^ 0x477f) & 0xFFFF
    return op, r8, s1, s2

def op_4512(plain_s1):
    # From 0x563f56..0x563fd4
    eax = ((plain_s1 ^ K_ENC) ^ 0x5c44c61e) & MASK32
    ecx = ((eax * 0x6aab) & MASK32) ^ 0xcd5b5ef6
    eax2 = ((eax * 0xd556) & MASK32) & 0x9ab6bdec
    eax = (eax2 + ecx + 0x5ea3aee7) & MASK32
    q = (eax * 0x35c5ebbb) >> 0x2d
    idx = (eax - q * 0x9858) & MASK32
    eax = struct.unpack_from("<I", TBL_A, idx * 4)[0]
    ecx = ((eax >> 4) & 0xf91b511) ^ 0x4110110
    edx = (-((ecx + ecx) & 0xb232222)) & MASK32
    ecx = ((ecx + edx + 0xd5f7dbd5) ^ 0x54d3dba5) & MASK32
    edx = (-((ecx + ecx) & 0xe7c25628)) & MASK32
    ecx = (ecx + edx + 0x73e12b14) & MASK32
    ecx = (ecx ^ eax ^ 0xe07e2d38) & MASK32
    return ecx ^ K_ENC

def op_453d(plain_s1):
    # From 0x5641a1..0x5641ea
    eax = (plain_s1 ^ K_ENC) & MASK32
    ecx = (eax ^ 0x44c632) & MASK32
    edx = (eax ^ 0x5c000000) & MASK32
    # shrd edx, ecx, 0x18
    edx = ((edx >> 0x18) | ((ecx & 0xFFFFFF) << 8)) & MASK32
    edx = (edx ^ 0x64f38b63) & MASK32
    # rol edx, 0x18
    edx = (((edx << 0x18) | (edx >> 8)) & MASK32)
    rdx = (edx ^ 0x6364f399) & MASK32
    cl = ((eax & 0xFF) ^ 0xb3) & 0xFF
    al = (((((eax & 0xFF) * 2) & 0xfc) ^ 0x9b) + cl + 0x10) & 0xFF
    idx = rdx % len(TBL_B)
    al = (al ^ TBL_B[idx] ^ 0x7d) & 0xFF
    return al

# Opcode table for dynamic array ops
MALLOC_OPS = {
    0x44fc: "d98", 0x44d4: "da0", 0x44d0: "df8", 0x44d9: "d08", 0x44dc: "e28",
    0x44e2: "d68", 0x44e3: "d90", 0x4502: "de0", 0x4504: "e18", 0x450c: "eb0",
    0x450e: "e98", 0x451d: "e20", 0x4527: "dd8", 0x452a: "d40", 0x453a: "d70",
    0x453c: "e30", 0x4541: "e90", 0x4544: "e78",
}
CHK_OPS = {
    0x44e1: "d98", 0x4501: "da0", 0x44f8: "df8", 0x44f3: "d08", 0x4511: "e28",
    0x452c: "d68", 0x4548: "d90", 0x452d: "de0", 0x4543: "e18", 0x4545: "eb0",
    0x44d6: "e98", 0x44e7: "e20", 0x44d1: "dd8", 0x4519: "d40", 0x4517: "d70",
    0x44f7: "e30", 0x4540: "e90", 0x44ea: "e78",
}
LD_U32_OPS = {
    0x44cb: "dd8", 0x44da: "e90", 0x44e6: "d90", 0x44e8: "e20", 0x44ed: "e78",
    0x44ee: "d08", 0x4522: "d40", 0x4515: "df8",  # measured: df8[idx] matches; the earlier d68 mapping was wrong
}
ST_U32_OPS = {
    0x44d3: "d70", 0x44e4: "e20", 0x44f1: "dd8", 0x44f4: "d40", 0x44fa: "e90",
    0x44ff: "e78", 0x4505: "eb0", 0x4507: "df8", 0x4509: "d68", 0x4513: "d90",
    0x451a: "e30", 0x451e: "e18", 0x451f: "e28", 0x4523: "d08", 0x452b: "e98",
    0x4542: "de0",
}
FREE_OPS = {
    0x44ca: "e90", 0x44cc: "e78", 0x44cf: "df8", 0x44d5: "e20", 0x44df: "da0",
    0x44e5: "d70", 0x44eb: "d68", 0x44ef: "eb0", 0x44f0: "d40", 0x4503: "dd8",
    0x4508: "d98", 0x450d: "e30", 0x4514: "e18", 0x4516: "d08", 0x4526: "e98",
    0x453e: "d90", 0x453f: "de0", 0x4549: "e28",
}

# Pre-decode bytecode
INSNS = {}
if USE_STATIC:
    with open(STATIC_INSNS, "rb") as f:
        _raw = f.read()
    for _i, _pc in enumerate(range(0x18, 0x6990, 2)):
        INSNS[_pc] = struct.unpack_from("<4I", _raw, _i * 16)
else:
    for pc in range(0x18, 0x6990, 2):
        INSNS[pc] = fetch_insn(pc)

def run_vm(s198_bytes, s548_bytes, d80_plain_bytes, max_steps=2000000):
    vreg = decode_vreg_init()
    def wreg(idx, val):
        if idx < 0x790:
            vreg[idx] = val & 0xFF
        elif idx < len(vreg):
            vreg[idx] = val & MASK32

    mem_u8 = {
        "198": bytearray(s198_bytes),
        "548": bytearray(s548_bytes),
        "d80": bytearray(d80_plain_bytes),
    }
    mem_u32 = {}
    rk88 = {}
    d98_snap = None
    da0_snap = None
    pc = 0x18
    steps = 0
    seen_ops = Counter()

    while pc != 0x6990 and steps < max_steps:
        op, r8, s1, s2 = INSNS[pc]
        seen_ops[op] += 1
        steps += 1
        next_pc = pc + 2

        if op == 0x44de: # XOR
            wreg(r8, vreg[s1] ^ vreg[s2])
        elif op == 0x44e9: # ADD
            wreg(r8, vreg[s1] + vreg[s2])
        elif op == 0x44f5: # SUB
            wreg(r8, vreg[s1] - vreg[s2])
        elif op == 0x4506: # MUL
            wreg(r8, vreg[s1] * vreg[s2])
        elif op == 0x4529: # SHL
            wreg(r8, vreg[s1] << (vreg[s2] & 31))
        elif op == 0x4546: # SHR
            wreg(r8, (vreg[s1] & MASK32) >> (vreg[s2] & 31))
        elif op == 0x4510: # AND
            wreg(r8, vreg[s1] & vreg[s2])
        elif op == 0x44d8: # OR
            wreg(r8, vreg[s1] | vreg[s2])
        elif op == 0x44fd: # MOD
            wreg(r8, (vreg[s1] & MASK32) % (vreg[s2] & MASK32))
        elif op == 0x44d7: # DIV
            wreg(r8, (vreg[s1] & MASK32) // (vreg[s2] & MASK32))
        elif op == 0x44f2: # EQ
            wreg(r8, 1 if vreg[s1] == vreg[s2] else 0)
        elif op == 0x4528: # s1 >= s2 (unsigned)
            wreg(r8, 0 if (vreg[s2] & MASK32) > (vreg[s1] & MASK32) else 1)
        elif op == 0x4521: # s1 > s2 (unsigned)
            wreg(r8, 1 if (vreg[s2] & MASK32) < (vreg[s1] & MASK32) else 0)
        elif op == 0x450a: # LOGAND
            wreg(r8, 1 if (vreg[s1] != 0 and vreg[s2] != 0) else 0)
        elif op == 0x450f: # JZ
            if vreg[s1] == 0:
                next_pc = (vreg[r8] + 2) & MASK32
        elif op == 0x44fe: # NOP
            pass
        elif op == 0x4512: # CONST_POOL
            wreg(r8, op_4512(vreg[s1]))
        elif op == 0x453d: # LD_RO277
            wreg(r8, op_453d(vreg[s1]))
        elif op == 0x4525: # LD_D98
            wreg(r8, (mem_u8["d98"][vreg[s1]] ^ 0x28) & 0xFF)  # reads of d98 are encoded with ^0x28
        elif op == 0x4524: # ST_D98
            # Semantics confirmed by measurement (2026-11-25):
            #   idx = vreg[r8] (no extra decoding)
            #   val = (vreg[s1] & 0xFF) ^ 0x28
            # Evidence: at the first store vreg[525] holds 0x1c and the byte
            # written is 0x34 = 0x1c ^ 0x28; the consumer reads it back with the
            # same xor 0x28, so both sides agree.
            mem_u8["d98"][vreg[r8]] = (vreg[s1] ^ 0x28) & 0xFF
        elif op == 0x44e0: # LD_D80
            wreg(r8, mem_u8["d80"][vreg[s1]])
        elif op == 0x453b: # ST_D80
            mem_u8["d80"][vreg[r8]] = vreg[s1] & 0xFF
        elif op == 0x451b: # LD_DA0
            wreg(r8, mem_u8["da0"][vreg[s1]])
        elif op == 0x4547: # ST_DA0
            mem_u8["da0"][vreg[r8]] = vreg[s1] & 0xFF
        elif op == 0x44f9: # LD_548
            wreg(r8, mem_u8["548"][vreg[s1]])
        elif op == 0x4518: # LD_198
            wreg(r8, mem_u8["198"][vreg[s1]])
        elif op == 0x44dd: # ST_198
            mem_u8["198"][vreg[r8]] = vreg[s1] & 0xFF
        elif op == 0x44ce: # ST_RK88
            rk88[vreg[r8]] = vreg[s1] & MASK32
        elif op in MALLOC_OPS:
            nm = MALLOC_OPS[op]
            sz = vreg[s1]
            if nm in ("d98", "da0"):
                mem_u8[nm] = bytearray(sz)
            else:
                mem_u32[nm] = [0] * (sz // 4 + 4)
        elif op in CHK_OPS:
            nm = CHK_OPS[op]
            exists = (nm in mem_u8) or (nm in mem_u32)
            wreg(r8, 0 if exists else 1)
        elif op in LD_U32_OPS:
            nm = LD_U32_OPS[op]
            wreg(r8, mem_u32[nm][vreg[s1]])
        elif op in ST_U32_OPS:
            nm = ST_U32_OPS[op]
            mem_u32[nm][vreg[r8]] = vreg[s1] & MASK32
        elif op in FREE_OPS:
            nm = FREE_OPS[op]
            if nm == "d98": d98_snap = bytes(mem_u8["d98"])
            if nm == "da0": da0_snap = bytes(mem_u8["da0"])
            mem_u8.pop(nm, None)
            mem_u32.pop(nm, None)
        else:
            raise RuntimeError(f"Unknown op {op:#06x} at pc={pc:#06x} step={steps}")

        pc = next_pc

    return d98_snap, da0_snap, rk88, steps, pc, seen_ops
