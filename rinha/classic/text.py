"""Classic text/subtitle track (clcp / TT=0x23) key and IV derivation.

Runs the generated straight-line core of VM #3 (0x56d33c..0x5734c0) against
static .rodata tables exported under rinha/data, captures the 88 RK words at
0x572018, and decodes them with M_INV_KR6_TEXT to recover the AES-128 key.
Pure Python stdlib; never opens a shared library or emulator at run time.
"""
from __future__ import annotations

import os
import struct

from . import decode, vm

__all__ = ["parse_sinf2", "derive_rk88", "derive_text_key_iv"]

K_ENC = 0x5C44C60D
_VREG_LEN = 7845
_ENTRY = 0x56D33C
_RK_HOOK = 0x572018
_END_HOOK = 0x5733A8
_END_RCX = 0x5C444BC6

_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
_VREGINIT_PATH = os.path.join(_DATA, "r6_text_vm_vreginit.bin")
_RO_SPECS = (
    (0x10BCA0, "r6_text_vm_ro_10bca0.bin"),
    (0x148680, "r6_text_vm_ro_148680.bin"),
    (0x267F80, "r6_text_vm_ro_267f80.bin"),
)

_D80 = bytes.fromhex(
    "3f6fec3ebff9190a42903e7af3d2398439232a3c9fce1d84b848bb3b97df847874c7f0e97582830120cf169fc037b831"
    "11dafe082fe916b3b3170011cb7fae8a054e0d36a13660a6eac52c5d138fee60d3de2654174bcf1fd235d9db8b9a8ff0"
    "54a60ca2e623e2dc757f31e4cc547435f62c491317d02bc7f8d149d1f9b0b596aa98e1e428faa88f4330a69d66d20339"
    "55f1f4c3a05159a0d22d9c498e05437c91ee58d194f133084001ed7f77d8ec6f142b1c921edc82047b227c139af8bc39"
    "6e716a5edc4221cacc8f6cb99355cb056f7b1de56573aa8dfc8eaa03cea6bd2de7cd46847bdc8e919e6104e354a59767"
    "39f2d1f12d0ba9c64e940fc5bbac712625eb1e0321fb38cace7861577a644e4a44b546446c05e92f900a82021b805733"
    "7aa5c5fdabcc86d9cea0ff82ef3ee3417932b3702f4d2abda49ad937442017ab3b422215596425ff92810d367f521944"
    "6106a57df8c27c04648f43c720660b1c6b2147e226c1b5d3f05e38d25562f955c10f884d25eb5a8106bbeada7942737b"
) + bytes(128)

_GLOBALS = {
    0x7110A8: 0x9FEDA765924170E1,
    0x711068: 0x50000000,
    0x711A90: 0,
    0x711A98: 0x50000000 ^ 0x706EF8FBC44DB258,
}

_ENTRY_REGS = {
    "rax": _ENTRY,
    "rbx": 0x0,
    "rcx": 0x148680,
    "rdx": 0x8D442408,
    "rsi": 0x41C3A3CA,
    "rdi": 0x8BEF4FE0,
    "rbp": vm.RBP,
    "rsp": vm.RBP - 0x6078,
    "r8": K_ENC,
    "r9": 0x5674D6,
    "r10": 0x0,
    "r11": 0x5C44D8A8,
    "r12": 0x7A921D66,
    "r13": 0x279,
    "r14": _VREG_LEN,
    "r15": 0x27A,
}

_GEN = None
_RO_SEGS = None
_VREG_CACHE = None


def _blocks():
    global _GEN
    if _GEN is None:
        from . import vm3_gen

        _GEN = vm3_gen.BLOCKS
    return _GEN


def _ro_segs():
    global _RO_SEGS
    if _RO_SEGS is None:
        segs = []
        for base_addr, fname in _RO_SPECS:
            with open(os.path.join(_DATA, fname), "rb") as fh:
                segs.append((base_addr, fh.read()))
        _RO_SEGS = tuple(segs)
    return _RO_SEGS


def _vreg_init():
    global _VREG_CACHE
    if _VREG_CACHE is None:
        with open(_VREGINIT_PATH, "rb") as fh:
            raw = fh.read()
        _VREG_CACHE = struct.unpack(f"<{_VREG_LEN}I", raw)
    return list(_VREG_CACHE)


def parse_sinf2(data: bytes):
    """Split out (IV, sinf_iv, sinf_body) from a TT=0x23 text sinf2 blob."""
    last = -1
    i = data.find(b"\x04\x10")
    while i >= 0:
        last = i
        i = data.find(b"\x04\x10", i + 1)
    if last < 0 or last + 18 > len(data):
        raise ValueError("no 16-byte IV (04 10) found in sinf2")
    iv = data[last + 2 : last + 18]
    b = data.find(b"\x04\x82\x01\x5c")
    if b < 0 or b + 352 > len(data):
        raise ValueError("no 05000002 block (04 82 01 5c) found in sinf2")
    tt = data[b + 7]
    if tt != 0x23:
        raise ValueError(f"expected text track type 0x23, got 0x{tt:02x}")
    return iv, data[b + 16 : b + 32], data[b + 32 : b + 352]


def _machine(s_iv: bytes, s_body: bytes):
    """Build the VM #3 emulator state for one text track."""
    machine = vm.VM(
        vreg_len=_VREG_LEN,
        img_segs=_ro_segs(),
        globals_init=_GLOBALS,
    )
    machine.vreg = _vreg_init()
    machine.slots["198"][:512] = s_iv + bytes(512 - len(s_iv))
    machine.slots["548"][:512] = s_body + bytes(512 - len(s_body))
    sd = vm.SLOT["d80"]
    d80_slot = machine.slots["d80"]
    for i in range(512):
        d80_slot[i] = _D80[i] ^ (((-31 * (sd + i)) & 0xFF) ^ 0xBB)
    rk_addr = machine.alloc(0x8000)
    machine.frame[0x368] = vm.VA
    machine.frame[0x198] = vm.SLOT["198"]
    machine.frame[0x548] = vm.SLOT["548"]
    machine.frame[0xD80] = vm.SLOT["d80"]
    machine.frame[0xEF0] = rk_addr
    machine.frame[0x0D4] = 320 ^ K_ENC
    machine.regs.update(_ENTRY_REGS)
    return machine


def derive_rk88(sinf2_bytes: bytes, max_steps: int = 10_000_000):
    """Run VM #3 and return (88 RK words, IV, executed block count)."""
    iv, s_iv, s_body = parse_sinf2(sinf2_bytes)
    machine = _machine(s_iv, s_body)
    from . import vm3_gen
    _, steps = vm3_gen.run_vm(machine, entry=_ENTRY, max_steps=max_steps)
    rk = machine.rk
    if len(rk) < 88:
        raise RuntimeError(f"VM #3 stopped after {steps} steps with only {len(rk)}/88 RK words")
    return [rk[i] for i in range(88)], iv, steps


def derive_text_key_iv(sinf2_bytes: bytes):
    """Return (key, iv, rk88, steps) for a TT=0x23 text/subtitle sinf2."""
    rk, iv, steps = derive_rk88(sinf2_bytes)
    key = decode.decode_rk88(list(rk), decode.M_INV_KR6_TEXT)["key"]
    return key, iv, rk, steps
