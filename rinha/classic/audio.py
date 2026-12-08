"""Classic audio track (t2 / sinf2) AES-128 key derivation.

Data: rinha/data/r2_audio_vm_vreginit.bin, r5_vm_ir.json, r5_dataimg.*
Flow: the 05000002 block of sinf2 -> whole-machine x86 emulation -> 88 RK
words -> AES-128 key.
"""
from __future__ import annotations

import os
import struct

from . import decode, vm

__all__ = ["parse_sinf2", "derive_rk88", "derive_audio_key_iv"]

K_ENC = 0x5c44c60d
_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
_VREGINIT = os.path.join(_DATA, "r2_audio_vm_vreginit.bin")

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


def parse_sinf2(data: bytes):
    """Split out (IV, sinf_iv, sinf_body); the rest comes from the 05000002 block."""
    i = data.find(b"\x04\x10")
    if i < 0:
        raise ValueError("no 16-byte IV (04 10) found in sinf2")
    iv = data[i + 2 : i + 18]
    b = data.find(b"\x04\x82\x01\x5c")
    if b < 0:
        raise ValueError("no 05000002 block (04 82 01 5c) found in sinf2")
    return iv, data[b + 16 : b + 32], data[b + 32 : b + 352]


_GEN = None
_VREG_CACHE = None

def _vreg_init():
    global _VREG_CACHE
    if _VREG_CACHE is None:
        with open(_VREGINIT, 'rb') as fh:
            raw = fh.read()
        _VREG_CACHE = struct.unpack('<4706I', raw) + (0,) * (0x1262 - 4706)
    return list(_VREG_CACHE)


def _blocks():
    global _GEN
    if _GEN is None:
        from . import vm_gen
        _GEN = vm_gen.BLOCKS
    return _GEN


def _machine(s_iv: bytes, s_body: bytes):
    """Build the emulator state for one track."""
    machine = vm.VM()
    machine.vreg = _vreg_init()
    machine.slots["198"][:512] = s_iv + bytes(512 - len(s_iv))
    machine.slots["548"][:512] = s_body + bytes(512 - len(s_body))
    sd = vm.SLOT["d80"]
    for i in range(512):
        machine.slots["d80"][i] = _D80[i] ^ (((-31 * (sd + i)) & 0xFF) ^ 0xBB)
    machine.frame[0x340] = vm.VA
    machine.frame[0x198] = vm.SLOT["198"]
    machine.frame[0x548] = vm.SLOT["548"]
    machine.frame[0xD80] = vm.SLOT["d80"]
    machine.frame[0x50] = vm.SLOT["50"]
    machine.regs["rbp"] = vm.RBP
    machine.regs["rsp"] = vm.RBP - 0x6078
    machine.regs["rax"] = 320 ^ K_ENC
    machine.regs["r13"] = 0x148680
    machine.regs["r15"] = 1044
    machine.regs["r12"] = 0xD66A911F
    return machine


def derive_rk88(sinf2_bytes: bytes, max_steps: int = 5_000_000):
    """Run the generated core and return (88 RK words, IV, executed block count)."""
    iv, s_iv, s_body = parse_sinf2(sinf2_bytes)
    machine = _machine(s_iv, s_body)
    from . import vm_gen
    _, steps = vm_gen.run_vm(machine, entry=0x567683, max_steps=max_steps)
    return [machine.rk.get(i, 0) for i in range(88)], iv, steps


_BC = None


def _bc():
    global _BC
    if _BC is None:
        from . import vm_bc
        _BC = vm_bc
    return _BC


def derive_rk88_bc(sinf2_bytes: bytes, max_steps: int = 2_000_000):
    """Same as derive_rk88 but driving the 101-handler bytecode interpreter."""
    iv, s_iv, s_body = parse_sinf2(sinf2_bytes)
    machine = _machine(s_iv, s_body)
    mod = _bc()
    seq = mod.SEQ_OF
    fns = mod.FNS
    rip = 0x567683
    while rip != 0x5676A0:
        rip = machine.step(rip)
    steps = 0
    while steps < max_steps and len(machine.rk) < 88:
        fns[seq[machine.regs["r11"] ^ K_ENC]](machine)
        steps += 1
    return [machine.rk.get(i, 0) for i in range(88)], iv, steps


def derive_audio_key_iv(sinf2_bytes: bytes):
    """Return (key, iv, rk88, steps)."""
    rk, iv, steps = derive_rk88(sinf2_bytes)
    key = decode.decode_rk88(list(rk))["key"]
    return key, iv, rk, steps
