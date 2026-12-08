"""Optimized pure-Python VM core (generated offline; stdlib only)."""
from __future__ import annotations

M32 = 0xFFFFFFFF
M64 = (1 << 64) - 1
BLOCKS = {}
_FRAME_OFFS = (80, 212, 408, 872, 1352, 3344, 3368, 3384, 3416, 3424, 3448, 3456, 3504, 3520, 3560, 3568, 3656, 3664, 3672, 3688, 3696, 3712, 3744, 3768, 3824)

def run_vm(m, entry=5690172, max_steps=10_000_000, use_hooks=True):
    regs = m.regs
    rax = regs["rax"]; rbx = regs["rbx"]; rcx = regs["rcx"]; rdx = regs["rdx"]
    rsi = regs["rsi"]; rdi = regs["rdi"]; rbp = regs["rbp"]; rsp = regs["rsp"]
    r8 = regs["r8"]; r9 = regs["r9"]; r10 = regs["r10"]; r11 = regs["r11"]
    r12 = regs["r12"]; r13 = regs["r13"]; r14 = regs["r14"]; r15 = regs["r15"]
    cf = m.cf
    vreg = m.vreg; vend = m.vend; frame = m.frame
    rdmem = m.rdmem; wrmem = m.wrmem; alloc = m.alloc; rk = m.rk
    f_80 = frame.get(80, 0)
    f_212 = frame.get(212, 0)
    f_408 = frame.get(408, 0)
    f_872 = frame.get(872, 0)
    f_1352 = frame.get(1352, 0)
    f_3344 = frame.get(3344, 0)
    f_3368 = frame.get(3368, 0)
    f_3384 = frame.get(3384, 0)
    f_3416 = frame.get(3416, 0)
    f_3424 = frame.get(3424, 0)
    f_3448 = frame.get(3448, 0)
    f_3456 = frame.get(3456, 0)
    f_3504 = frame.get(3504, 0)
    f_3520 = frame.get(3520, 0)
    f_3560 = frame.get(3560, 0)
    f_3568 = frame.get(3568, 0)
    f_3656 = frame.get(3656, 0)
    f_3664 = frame.get(3664, 0)
    f_3672 = frame.get(3672, 0)
    f_3688 = frame.get(3688, 0)
    f_3696 = frame.get(3696, 0)
    f_3712 = frame.get(3712, 0)
    f_3744 = frame.get(3744, 0)
    f_3768 = frame.get(3768, 0)
    f_3824 = frame.get(3824, 0)
    _ro0_u, _ro0_i, _ro0_n = m.ro_view(0x10bca0)
    _ro1_u, _ro1_i, _ro1_n = m.ro_view(0x148680)
    rip = entry
    steps = 0
    while steps < max_steps:
        if rip == 5714922:
            steps += 1
            if steps >= max_steps:
                rip = 5690207
                break
            r13 = r13 - 3 & 4294967295
            r14 = rcx & 4294967295 ^ 1548011021
            r8 = r14 * 9427 & 4294967295
            rax = r8 ^ 3821797228
            r9 = r14 * 18854 & 4294967295
            rdx = r9 & 3348627160
            rax = rax + rdx + 473170068 & 4294967295
            rdx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
            rax = rax - rdx & 4294967295
            rdx = 1096864
            r10 = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
            rax = r10 ^ 474269197
            r10 = r10 ^ 1073741824
            r10 = (r10 >> 30 | rax << 2) & 4294967295
            rdi = r10 >> 16
            rax = r10 & 65535 ^ 1743740923
            r10 = (r10 + r10 & 128740 ^ 81920) + rax & 4294967295
            rdi = rdi ^ 42692
            _v = rdi & 65535
            r11 = (_v - 65536 if _v & 32768 else _v) & 4294967295
            rax = 1 if r11 ^ 2147483648 > 2147493688 else 0
            _a = r11
            cf = 1 if _a < 10041 else 0
            rsi = 1 if _a ^ 2147483648 < 2147493689 else 0
            rdx = rsi * 219 & 4294967295
            rbx = (rax << 3) - rax + rdx + r13 & 4294967295
            r13 = r13 + rsi & 4294967295
            _v = r13
            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
            r12 = 1345152
            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
            rax = _v & 18446744073709551615
            rdx = 5690350
            rax = rax + 5690350 & 18446744073709551615
            steps += 1
            rip = rax
        elif rip == 5690431:
            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493659 else 0
            _a = r11 & 4294967295
            cf = 1 if _a < 10012 else 0
            rdx = 1 if _a ^ 2147483648 < 2147493660 else 0
            rsi = rdx * 101 & 4294967295
            rax = rsi + (rax << 3) + rbx & 4294967295
            rbx = rbx + rdx & 4294967295
            _v = rbx
            rdx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
            rdx = _v & 18446744073709551615
            rsi = 5690431
            rdx = rdx + 5690431 & 18446744073709551615
            steps += 1
            rip = rdx
        elif rip == 5714666:
            r10 = r10 - 1743780722 & 4294967295
            rcx = 1 if r10 > 2186 else 0
            _a = r10
            cf = 1 if _a < 2187 else 0
            rdx = 1 if _a < 2187 else 0
            rsi = rdx * 663 & 4294967295
            rbx = rcx * 658 + rsi + r13 & 4294967295
            rcx = rdx + r13 + 653 & 4294967295
            _v = rcx
            rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
            rdx = 1345152
            _v = (_ro1_i[rcx] if rcx < _ro1_n else ((_tmp := rdmem((1345152 + (rcx << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
            rcx = _v & 18446744073709551615
            rdx = 5714666
            rcx = rcx + 5714666 & 18446744073709551615
            steps += 1
            rip = rcx
        else:
            if rip < 5692941:
                if rip < 5691452:
                    if rip < 5691012:
                        if rip == 5690952:
                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493730 else 0
                            _a = r11 & 4294967295
                            cf = 1 if _a < 10083 else 0
                            rcx = 1 if _a ^ 2147483648 < 2147493731 else 0
                            rsi = (rcx << 7) - rcx - rcx & 4294967295
                            rax = rsi + (rax << 2) + rbx & 4294967295
                            rbx = rbx + rcx & 4294967295
                            _v = rbx
                            rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                            rcx = _v & 18446744073709551615
                            rdx = 5690952
                            rcx = rcx + 5690952 & 18446744073709551615
                            steps += 1
                            rip = rcx
                        else:
                            if rip == 5690485:
                                rdx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493645 else 0
                                _a = r11 & 4294967295
                                cf = 1 if _a < 9998 else 0
                                rsi = 1 if _a ^ 2147483648 < 2147493646 else 0
                                rcx = rsi * 35 & 4294967295
                                rdx = rdx + rdx & 4294967295
                                rcx = rcx - rdx + rax & 4294967295
                                rax = rax + rsi & 4294967295
                                _v = rax
                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                rax = _v & 18446744073709551615
                                rdx = 5690485
                                rax = rax + 5690485 & 18446744073709551615
                                steps += 1
                                rip = rax
                            else:
                                if rip == 5690541:
                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493638 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 9991 else 0
                                    rbx = 1 if _a ^ 2147483648 < 2147493639 else 0
                                    rsi = rbx + (rbx << 2) & 4294967295
                                    rsi = rsi + (rsi << 2) + rbx & 4294967295
                                    rax = rsi + (rax << 2) + rcx & 4294967295
                                    rcx = rcx + rbx & 4294967295
                                    _v = rcx
                                    rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rcx = _v & 18446744073709551615
                                    rdx = 5690541
                                    rcx = rcx + 5690541 & 18446744073709551615
                                    steps += 1
                                    rip = rcx
                                else:
                                    if rip == 5690601:
                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493634 else 0
                                        _a = r11 & 4294967295
                                        cf = 1 if _a < 9987 else 0
                                        rdx = 1 if _a ^ 2147483648 < 2147493635 else 0
                                        rsi = rdx + (rdx << 2) & 4294967295
                                        rcx = rcx + rcx + (rsi << 1) + rax & 4294967295
                                        rax = rax + rdx & 4294967295
                                        _v = rax
                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                        rax = _v & 18446744073709551615
                                        rdx = 5690601
                                        rax = rax + 5690601 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5690658:
                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493632 else 0
                                            _a = r11 & 4294967295
                                            cf = 1 if _a < 9985 else 0
                                            rdx = 1 if _a ^ 2147483648 < 2147493633 else 0
                                            rsi = rdx + (rdx << 3) & 4294967295
                                            rax = rax + (rax << 2) + rsi + rcx & 4294967295
                                            rcx = rcx + rdx & 4294967295
                                            _v = rcx
                                            rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                            rcx = _v & 18446744073709551615
                                            rdx = 5690658
                                            rcx = rcx + 5690658 & 18446744073709551615
                                            steps += 1
                                            rip = rcx
                                        else:
                                            if rip == 5690714:
                                                rcx = rdi & 65535
                                                rdx = 0
                                                rsi = 0
                                                _a = rcx
                                                cf = 1 if _a < 9984 else 0
                                                rdx = 1 if _a != 9984 else 0
                                                rsi = 1 if _a == 9984 else 0
                                                rcx = rsi + rsi & 4294967295
                                                rcx = rcx + (rcx << 1) & 4294967295
                                                r15 = rdx * 4294966260 - rcx + rax & 4294967295
                                                rsi = rsi + rax & 4294967295
                                                _v = rsi
                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                rax = _v & 18446744073709551615
                                                rcx = 5690714
                                                rax = rax + 5690714 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5690777:
                                                    r15 = r15 - 1030 & 4294967295
                                                    r8 = r8 & 4294967295 ^ 2092941262
                                                    r9 = (r9 & 4185882524) + r8 & 4294967295
                                                    rax = r9 + r9 + 109103626 & 3096022042
                                                    r9 = r9 - rax - 544920814 & 4294967295 ^ 1548011021
                                                    rax = ((r9 * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                    r9 = r9 - rax & 4294967295
                                                    rax = (_ro0_u[r9] if r9 < _ro0_n else rdmem((1096864 + (r9 << 2)) & 0xffffffffffffffff, 4))
                                                    rax = rax >> 14 & 65535 ^ 28947
                                                    rcx = -(rax + rax & 12670) & 4294967295
                                                    rax = rax + rcx + 1073289407 & 4294967295 ^ 1073322333
                                                    rcx = f_872
                                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                    f_212 = f_212 & 18446744069414584320 | rax
                                                    r10 = r10 - 1743780722 & 4294967295
                                                    rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                    rdx = f_3744
                                                    rcx = rcx ^ 1548011021
                                                    _ma = rdx + (rcx << 2) & 18446744073709551615
                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                        vreg[(_ma - 1075838976) >> 2] = rax
                                                    else:
                                                        wrmem(_ma, 4, rax)
                                                    rbx = r15
                                                    steps += 1
                                                    if steps >= max_steps:
                                                        rip = 5714828
                                                        break
                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                    rax = 0
                                                    rdx = 0
                                                    steps += 1
                                                    if steps >= max_steps:
                                                        rip = 5714856
                                                        break
                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                        break
                                                    _a = rcx & 4294967295
                                                    cf = 1 if _a < 1547979718 else 0
                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                    rsi = rdx * 665 & 4294967295
                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                    rax = rbx + rdx + 660 & 4294967295
                                                    _v = rax
                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                    rdx = 1345152
                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v & 18446744073709551615
                                                    rdx = 5714828
                                                    rax = rax + 5714828 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                elif rip == 5690172:
                                                    r13 = r13 + 6 & 4294967295
                                                    rax = f_212 & 4294967295
                                                    rcx = f_872
                                                    _ma = 25588 + rcx & 18446744073709551615
                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                        vreg[(_ma - 1075838976) >> 2] = rax
                                                    else:
                                                        wrmem(_ma, 4, rax)
                                                    rcx = 1548011010
                                                    f_80 = f_80 & 18446744069414584320 | 1518988495
                                                    steps += 1
                                                    rip = 5690207
                                                elif rip == 5690207:
                                                    r13 = r13 - 3 & 4294967295
                                                    r14 = rcx & 4294967295 ^ 1548011021
                                                    r8 = r14 * 9427 & 4294967295
                                                    rax = r8 ^ 3821797228
                                                    r9 = r14 * 18854 & 4294967295
                                                    rdx = r9 & 3348627160
                                                    rax = rax + rdx + 473170068 & 4294967295
                                                    rdx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                    rax = rax - rdx & 4294967295
                                                    rdx = 1096864
                                                    r10 = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                    rax = r10 ^ 474269197
                                                    r10 = r10 ^ 1073741824
                                                    r10 = (r10 >> 30 | rax << 2) & 4294967295
                                                    rdi = r10 >> 16
                                                    rax = r10 & 65535 ^ 1743740923
                                                    r10 = (r10 + r10 & 128740 ^ 81920) + rax & 4294967295
                                                    rdi = rdi ^ 42692
                                                    _v = rdi & 65535
                                                    r11 = (_v - 65536 if _v & 32768 else _v) & 4294967295
                                                    rax = 1 if r11 ^ 2147483648 > 2147493688 else 0
                                                    _a = r11
                                                    cf = 1 if _a < 10041 else 0
                                                    rsi = 1 if _a ^ 2147483648 < 2147493689 else 0
                                                    rdx = rsi * 219 & 4294967295
                                                    rbx = (rax << 3) - rax + rdx + r13 & 4294967295
                                                    r13 = r13 + rsi & 4294967295
                                                    _v = r13
                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                    r12 = 1345152
                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v & 18446744073709551615
                                                    rdx = 5690350
                                                    rax = rax + 5690350 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    raise KeyError(rip)
                    else:
                        if rip == 5691012:
                            rdx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493702 else 0
                            _a = r11 & 4294967295
                            cf = 1 if _a < 10055 else 0
                            rsi = 1 if _a ^ 2147483648 < 2147493703 else 0
                            rcx = rsi + (rsi << 3) & 4294967295
                            rcx = rcx + (rcx << 2) & 4294967295
                            rdx = rdx + rdx & 4294967295
                            rdx = rdx + (rdx << 1) & 4294967295
                            rcx = rcx - rdx + rax & 4294967295
                            rax = rax + rsi & 4294967295
                            _v = rax
                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                            rax = _v & 18446744073709551615
                            rdx = 5691012
                            rax = rax + 5691012 & 18446744073709551615
                            steps += 1
                            rip = rax
                        else:
                            if rip == 5691075:
                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493695 else 0
                                _a = r11 & 4294967295
                                cf = 1 if _a < 10048 else 0
                                rsi = 1 if _a ^ 2147483648 < 2147493696 else 0
                                rdi = rsi + (rsi << 3) & 4294967295
                                rax = rax + rax + (rdi << 1) + rcx & 4294967295
                                rcx = rcx + rsi & 4294967295
                                _v = rcx
                                rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                rcx = _v & 18446744073709551615
                                rdx = 5691075
                                rcx = rcx + 5691075 & 18446744073709551615
                                steps += 1
                                rip = rcx
                            else:
                                if rip == 5691133:
                                    rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493691 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10044 else 0
                                    rdx = 1 if _a ^ 2147483648 < 2147493692 else 0
                                    rsi = rdx << 4 & 4294967295 | rdx
                                    rcx = rsi + (rcx << 2) + rax & 4294967295
                                    rax = rax + rdx & 4294967295
                                    _v = rax
                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rax = _v & 18446744073709551615
                                    rdx = 5691133
                                    rax = rax + 5691133 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                elif rip == 5691191:
                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493689 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10042 else 0
                                    rdx = 1 if _a ^ 2147483648 < 2147493690 else 0
                                    rsi = rdx + (rdx + (rdx << 2) << 1) & 4294967295
                                    r13 = rsi + (rax << 2) + rcx & 4294967295
                                    rcx = rcx + rdx & 4294967295
                                    _v = rcx
                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rax = _v & 18446744073709551615
                                    rcx = 5691191
                                    rax = rax + 5691191 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                elif rip == 5691250:
                                    r13 = r13 - 860 & 4294967295
                                    rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                    rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                    rcx = rax * 9427 & 4294967295 ^ 2145353723
                                    rax = (rax * 18854 & 4290707446) + rcx - 2145353723 & 4294967295
                                    rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                    rax = rax - rcx & 4294967295
                                    rcx = 1096864
                                    rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                    rcx = rax << 2 & 4294967295 ^ 1897076788
                                    rdx = -(rcx + rcx & 3096022040) & 4294967295
                                    rcx = rcx + rdx + 1548011021 & 4294967295
                                    rax = rax >> 30
                                    rdx = rcx & 65535 ^ rax ^ 25221
                                    rax = f_872
                                    rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                    f_212 = f_212 & 18446744069414584320 | rdx
                                    rcx = rcx >> 16 ^ 56742
                                    rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                    rax = 1548011021
                                    rcx = rcx ^ 1548011021
                                    rdx = rdx ^ 2746956274
                                    rax = rdx + rcx + 1 & 4294967295
                                    rdx = rdx + rcx & 4294967295
                                    rcx = rdx + rdx + 2 & 4294967295
                                    steps += 1
                                    if steps >= max_steps:
                                        rip = 5709338
                                        break
                                    rcx = rcx & 3096022042
                                    rax = rax - rcx + 1548011021 & 4294967295
                                    steps += 1
                                    rip = 5714666
                                else:
                                    raise KeyError(rip)
                else:
                    if rip < 5692107:
                        if rip == 5692041:
                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493652 else 0
                            _a = r11 & 4294967295
                            cf = 1 if _a < 10005 else 0
                            rdx = 1 if _a ^ 2147483648 < 2147493653 else 0
                            rsi = rdx << 2
                            rdi = rsi + (rsi << 2) & 4294967295
                            rax = rax + rax & 4294967295
                            rax = rax + (rax << 1) & 4294967295
                            rdi = rdi - rax + rcx & 4294967295
                            rdx = rdx + rcx & 4294967295
                            _v = rdx
                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                            rax = _v & 18446744073709551615
                            rcx = 5692041
                            rax = rax + 5692041 & 18446744073709551615
                            steps += 1
                            rip = rax
                        else:
                            if rip == 5691452:
                                rdx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493674 else 0
                                _a = r11 & 4294967295
                                cf = 1 if _a < 10027 else 0
                                rsi = 1 if _a ^ 2147483648 < 2147493675 else 0
                                rbx = rsi << 3
                                rbx = rbx + (rbx << 2) & 4294967295
                                rdx = rdx + rdx & 4294967295
                                rbx = rbx - rdx + rax & 4294967295
                                rsi = rsi + rax & 4294967295
                                _v = rsi
                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                rax = _v & 18446744073709551615
                                rdx = 5691452
                                rax = rax + 5691452 & 18446744073709551615
                                steps += 1
                                rip = rax
                            else:
                                if rip == 5691515:
                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493666 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10019 else 0
                                    rdx = 1 if _a ^ 2147483648 < 2147493667 else 0
                                    r15 = rdx + (rdx << 3) & 4294967295
                                    rsi = (rax << 3) - rax & 4294967295
                                    rax = rsi + (r15 << 1) + rbx & 4294967295
                                    rbx = rbx + rdx & 4294967295
                                    _v = rbx
                                    rdx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rdx = _v & 18446744073709551615
                                    rsi = 5691515
                                    rdx = rdx + 5691515 & 18446744073709551615
                                    steps += 1
                                    rip = rdx
                                else:
                                    if rip == 5691723:
                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493744 else 0
                                        _a = r11 & 4294967295
                                        cf = 1 if _a < 10097 else 0
                                        rsi = 1 if _a ^ 2147483648 < 2147493745 else 0
                                        rbx = (rsi << 6 & 4294967295 | rsi) + (rcx << 2) & 4294967295
                                        rbx = rbx + rax & 4294967295
                                        rax = rax + rsi & 4294967295
                                        _v = rax
                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                        rax = _v & 18446744073709551615
                                        rcx = 5691723
                                        rax = rax + 5691723 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5691581:
                                            rdx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493662 else 0
                                            _a = r11 & 4294967295
                                            cf = 1 if _a < 10015 else 0
                                            rsi = 1 if _a ^ 2147483648 < 2147493663 else 0
                                            rdi = rsi + (rsi << 2) & 4294967295
                                            rbx = rsi + (rdi << 2) & 4294967295
                                            rdi = rdx + (rdx + (rdx << 1) << 2) & 4294967295
                                            rdi = rdi + rbx + rax & 4294967295
                                            rax = rax + rsi & 4294967295
                                            _v = rax
                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                            rax = _v & 18446744073709551615
                                            rdx = 5691581
                                            rax = rax + 5691581 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip == 5691645:
                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493660 else 0
                                                _a = r11 & 4294967295
                                                cf = 1 if _a < 10013 else 0
                                                rcx = 1 if _a ^ 2147483648 < 2147493661 else 0
                                                rdx = rcx * 4294966354 & 4294967295
                                                r13 = rax + (rax << 1) + rdx + rdi & 4294967295
                                                rdi = rdi + rcx & 4294967295
                                                _v = rdi
                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                rax = _v & 18446744073709551615
                                                rcx = 5691645
                                                rax = rax + 5691645 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5691781:
                                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493737 else 0
                                                    _a = r11 & 4294967295
                                                    cf = 1 if _a < 10090 else 0
                                                    rcx = 1 if _a ^ 2147483648 < 2147493738 else 0
                                                    rdx = rcx + (rcx << 3) & 4294967295
                                                    rdx = rdx + (rdx << 1) + rcx + rcx & 4294967295
                                                    rdi = rdx + (rax << 1) + rbx & 4294967295
                                                    rbx = rbx + rcx & 4294967295
                                                    _v = rbx
                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                    rax = _v & 18446744073709551615
                                                    rcx = 5691781
                                                    rax = rax + 5691781 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5691844:
                                                        rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493733 else 0
                                                        _a = r11 & 4294967295
                                                        cf = 1 if _a < 10086 else 0
                                                        rdx = 1 if _a ^ 2147483648 < 2147493734 else 0
                                                        rcx = rdx << 4 & 4294967295 | rdx
                                                        rax = rax + (rax << 1) & 4294967295
                                                        rcx = rcx - rax + rdi & 4294967295
                                                        rdi = rdi + rdx & 4294967295
                                                        _v = rdi
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                        rax = _v & 18446744073709551615
                                                        rdx = 5691844
                                                        rax = rax + 5691844 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5691904:
                                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493731 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10084 else 0
                                                            rdi = 1 if _a ^ 2147483648 < 2147493732 else 0
                                                            rbx = rdi << 2
                                                            rax = rax + (rax << 1) - rbx + rcx & 4294967295
                                                            rdi = rdi + rcx & 4294967295
                                                            _v = rdi
                                                            rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rcx = _v & 18446744073709551615
                                                            rdx = 5691904
                                                            rcx = rcx + 5691904 & 18446744073709551615
                                                            steps += 1
                                                            rip = rcx
                                                        else:
                                                            if rip < 5692019:
                                                                if rip == 5691707:
                                                                    cf = 1 if f_3344 & 4294967295 < 1 else 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5713679
                                                                        break
                                                                    rax = 1548011021
                                                                    rax = 1548011021 - cf & 4294967295
                                                                    steps += 1
                                                                    rip = 5714666
                                                                elif rip == 5691966:
                                                                    rdi = f_3368
                                                                    rcx = 0
                                                                    rdx = 0
                                                                    _t = rdi
                                                                    cf = 0
                                                                    rcx = 1 if _t == 0 else 0
                                                                    rdx = 1 if _t != 0 else 0
                                                                    rcx = rcx + rdx & 4294967295
                                                                    rbx = rcx * 4294966542 + rax & 4294967295
                                                                    rdx = rdx + rax & 4294967295
                                                                    _v = rdx
                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                    rax = _v & 18446744073709551615
                                                                    rcx = 5691966
                                                                    rax = rax + 5691966 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                else:
                                                                    raise KeyError(rip)
                                                            else:
                                                                if rip == 5692019:
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5692024
                                                                        break
                                                                    f_3368 = 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714828
                                                                        break
                                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                                    rax = 0
                                                                    rdx = 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714856
                                                                        break
                                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                        break
                                                                    _a = rcx & 4294967295
                                                                    cf = 1 if _a < 1547979718 else 0
                                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                    rsi = rdx * 665 & 4294967295
                                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                                    rax = rbx + rdx + 660 & 4294967295
                                                                    _v = rax
                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                    rdx = 1345152
                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v & 18446744073709551615
                                                                    rdx = 5714828
                                                                    rax = rax + 5714828 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                elif rip == 5692024:
                                                                    f_3368 = 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714828
                                                                        break
                                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                                    rax = 0
                                                                    rdx = 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714856
                                                                        break
                                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                        break
                                                                    _a = rcx & 4294967295
                                                                    cf = 1 if _a < 1547979718 else 0
                                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                    rsi = rdx * 665 & 4294967295
                                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                                    rax = rbx + rdx + 660 & 4294967295
                                                                    _v = rax
                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                    rdx = 1345152
                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v & 18446744073709551615
                                                                    rdx = 5714828
                                                                    rax = rax + 5714828 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                else:
                                                                    raise KeyError(rip)
                    else:
                        if rip < 5692225:
                            if rip == 5692107:
                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493648 else 0
                                _a = r11 & 4294967295
                                cf = 1 if _a < 10001 else 0
                                rdx = 1 if _a ^ 2147483648 < 2147493649 else 0
                                rcx = rdx + (rdx + (rdx << 2) << 1) & 4294967295
                                rax = rax + rax & 4294967295
                                rcx = rcx - rax + rdi & 4294967295
                                rdi = rdi + rdx & 4294967295
                                _v = rdi
                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                rax = _v & 18446744073709551615
                                rdx = 5692107
                                rax = rax + 5692107 & 18446744073709551615
                                steps += 1
                                rip = rax
                            elif rip == 5692167:
                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493646 else 0
                                _a = r11 & 4294967295
                                cf = 1 if _a < 9999 else 0
                                rdx = 1 if _a ^ 2147483648 < 2147493647 else 0
                                rsi = rdx + (rdx << 1) & 4294967295
                                r13 = rsi + (rax << 2) + rcx & 4294967295
                                rcx = rcx + rdx & 4294967295
                                _v = rcx
                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                rax = _v & 18446744073709551615
                                rcx = 5692167
                                rax = rax + 5692167 & 18446744073709551615
                                steps += 1
                                rip = rax
                            else:
                                raise KeyError(rip)
                        else:
                            if rip == 5692225:
                                r13 = r13 - 988 & 4294967295
                                rax = 1 + r14 & 4294967295
                                rcx = rax ^ 2109734635
                                rax = (rcx + ((rax & 4257218283) << 1)) * 9427 + 1525143631 & 4294967295
                                rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                rax = rax - rcx & 4294967295
                                rcx = 1096864
                                rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                rcx = rax ^ 474269197
                                rax = rax ^ 1073741824
                                rax = (rax >> 30 | rcx << 2) & 4294967295
                                rcx = rax & 65535
                                rax = rax >> 16 ^ 33250
                                rcx = rcx ^ 29334
                                rdx = -(rcx + rcx & 116980) & 4294967295
                                rcx = rcx + rdx + 1796727930 & 4294967295 ^ 995356773
                                rdx = -(rcx + rcx & 12333520) & 4294967295
                                rcx = rcx + rdx + 115218664 & 4294967295
                                rdx = f_872
                                rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                f_212 = f_212 & 18446744069414584320 | rax
                                rcx = rcx ^ 1452989160
                                rax = (rax ^ (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))))
                                rax = rax ^ 1548011021
                                steps += 1
                                if steps >= max_steps:
                                    rip = 5714666
                                    break
                                r10 = r10 - 1743780722 & 4294967295
                                rcx = 1 if r10 > 2186 else 0
                                _a = r10
                                cf = 1 if _a < 2187 else 0
                                rdx = 1 if _a < 2187 else 0
                                rsi = rdx * 663 & 4294967295
                                rbx = rcx * 658 + rsi + r13 & 4294967295
                                rcx = rdx + r13 + 653 & 4294967295
                                _v = rcx
                                rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                rdx = 1345152
                                _v = (_ro1_i[rcx] if rcx < _ro1_n else ((_tmp := rdmem((1345152 + (rcx << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                rcx = _v & 18446744073709551615
                                rdx = 5714666
                                rcx = rcx + 5714666 & 18446744073709551615
                                steps += 1
                                rip = rcx
                            else:
                                if rip == 5692406:
                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493709 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10062 else 0
                                    rdx = 1 if _a ^ 2147483648 < 2147493710 else 0
                                    rsi = rdx << 5 & 4294967295
                                    rbx = rsi + (rax << 2) + rcx & 4294967295
                                    rcx = rcx + rdx & 4294967295
                                    _v = rcx
                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rax = _v & 18446744073709551615
                                    rcx = 5692406
                                    rax = rax + 5692406 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip == 5692597:
                                        rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493681 else 0
                                        _a = r11 & 4294967295
                                        cf = 1 if _a < 10034 else 0
                                        rdx = 1 if _a ^ 2147483648 < 2147493682 else 0
                                        rcx = rdx << 3
                                        rcx = rcx + (rcx << 1) & 4294967295
                                        rax = rax << 2 & 4294967295
                                        rcx = rcx - rax + rbx & 4294967295
                                        rdx = rdx + rbx & 4294967295
                                        _v = rdx
                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                        rax = _v & 18446744073709551615
                                        rdx = 5692597
                                        rax = rax + 5692597 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5692660:
                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493677 else 0
                                            _a = r11 & 4294967295
                                            cf = 1 if _a < 10030 else 0
                                            rdx = 1 if _a ^ 2147483648 < 2147493678 else 0
                                            rsi = rdx + (rdx << 2) & 4294967295
                                            rdi = rdx + (rsi << 1) & 4294967295
                                            rax = rax + rax & 4294967295
                                            rdi = rdi - rax + rcx & 4294967295
                                            rcx = rcx + rdx & 4294967295
                                            _v = rcx
                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                            rax = _v & 18446744073709551615
                                            rcx = 5692660
                                            rax = rax + 5692660 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip == 5692461:
                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493705 else 0
                                                _a = r11 & 4294967295
                                                cf = 1 if _a < 10058 else 0
                                                rdx = 1 if _a ^ 2147483648 < 2147493706 else 0
                                                rcx = rdx + (rdx << 1) & 4294967295
                                                rax = rax << 2 & 4294967295
                                                rcx = rax + (rcx << 1) + rbx & 4294967295
                                                rbx = rbx + rdx & 4294967295
                                                _v = rbx
                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                rax = _v & 18446744073709551615
                                                rdx = 5692461
                                                rax = rax + 5692461 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5692720:
                                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493675 else 0
                                                    _a = r11 & 4294967295
                                                    cf = 1 if _a < 10028 else 0
                                                    rcx = 1 if _a ^ 2147483648 < 2147493676 else 0
                                                    rbx = rcx + (rcx << 3) & 4294967295
                                                    rax = rax + rax & 4294967295
                                                    rbx = rbx - rax + rdi & 4294967295
                                                    rdi = rdi + rcx & 4294967295
                                                    _v = rdi
                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                    rax = _v & 18446744073709551615
                                                    rcx = 5692720
                                                    rax = rax + 5692720 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5692520:
                                                        rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493703 else 0
                                                        _a = r11 & 4294967295
                                                        cf = 1 if _a < 10056 else 0
                                                        rdx = 1 if _a ^ 2147483648 < 2147493704 else 0
                                                        rsi = rdx * 4294966495 & 4294967295
                                                        rax = rax + (rax << 1) & 4294967295
                                                        r13 = rsi + (rax << 1) + rcx & 4294967295
                                                        rcx = rcx + rdx & 4294967295
                                                        _v = rcx
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                        rax = _v & 18446744073709551615
                                                        rcx = 5692520
                                                        rax = rax + 5692520 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5692582:
                                                            cf = 1 if f_3688 & 4294967295 < 1 else 0
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5713679
                                                                break
                                                            rax = 1548011021
                                                            rax = 1548011021 - cf & 4294967295
                                                            steps += 1
                                                            rip = 5714666
                                                        elif rip == 5692775:
                                                            rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                            rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                                            rcx = rax * 9427 & 4294967295 ^ 1605203711
                                                            rax = (rax * 18854 & 3210407422) + rcx - 1605203711 & 4294967295
                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            rax = rax - rcx & 4294967295
                                                            rcx = 1096864
                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                            rcx = rax ^ 474269197
                                                            rax = rax ^ 1073741824
                                                            rax = (rax >> 30 | rcx << 2) & 4294967295
                                                            rbx = rbx - 905 & 4294967295
                                                            rcx = rax ^ 3718668932
                                                            f_212 = f_212 & 18446744069414584320 | rcx
                                                            rax = rax >> 16 ^ 33250
                                                            rcx = f_872
                                                            rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rdi = rdi ^ 1548011021
                                                            rax = alloc(rdi)
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5692928
                                                                break
                                                            f_3424 = rax
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5714828
                                                                break
                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                            rax = 0
                                                            rdx = 0
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5714856
                                                                break
                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                break
                                                            _a = rcx & 4294967295
                                                            cf = 1 if _a < 1547979718 else 0
                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                            rsi = rdx * 665 & 4294967295
                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                            rax = rbx + rdx + 660 & 4294967295
                                                            _v = rax
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            rdx = 1345152
                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v & 18446744073709551615
                                                            rdx = 5714828
                                                            rax = rax + 5714828 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5692928:
                                                            f_3424 = rax
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5714828
                                                                break
                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                            rax = 0
                                                            rdx = 0
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5714856
                                                                break
                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                break
                                                            _a = rcx & 4294967295
                                                            cf = 1 if _a < 1547979718 else 0
                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                            rsi = rdx * 665 & 4294967295
                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                            rax = rbx + rdx + 660 & 4294967295
                                                            _v = rax
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            rdx = 1345152
                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v & 18446744073709551615
                                                            rdx = 5714828
                                                            rax = rax + 5714828 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            raise KeyError(rip)
            else:
                if rip < 5698470:
                    if rip < 5695134:
                        if rip < 5693607:
                            if rip < 5693354:
                                if rip == 5692941:
                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493751 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10104 else 0
                                    rdx = 1 if _a ^ 2147483648 < 2147493752 else 0
                                    rcx = (rdx << 5) - rdx - rdx & 4294967295
                                    rax = rax + rax & 4294967295
                                    rax = rax + (rax << 1) & 4294967295
                                    rcx = rcx - rax + rbx & 4294967295
                                    rbx = rbx + rdx & 4294967295
                                    _v = rbx
                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rax = _v & 18446744073709551615
                                    rdx = 5692941
                                    rax = rax + 5692941 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip == 5693298:
                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493641 else 0
                                        _a = r11 & 4294967295
                                        cf = 1 if _a < 9994 else 0
                                        rdx = 1 if _a ^ 2147483648 < 2147493642 else 0
                                        rcx = rcx + (rcx << 1) & 4294967295
                                        rcx = rcx + rcx + (rdx << 3) + rax & 4294967295
                                        rax = rax + rdx & 4294967295
                                        _v = rax
                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                        rax = _v & 18446744073709551615
                                        rdx = 5693298
                                        rax = rax + 5693298 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5693005:
                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493747 else 0
                                            _a = r11 & 4294967295
                                            cf = 1 if _a < 10100 else 0
                                            rsi = 1 if _a ^ 2147483648 < 2147493748 else 0
                                            rdi = rsi + (rsi + (rsi << 3) << 1) & 4294967295
                                            rdi = rdi + (rax << 2) + rcx & 4294967295
                                            rcx = rcx + rsi & 4294967295
                                            _v = rcx
                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                            rax = _v & 18446744073709551615
                                            rcx = 5693005
                                            rax = rax + 5693005 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        elif rip == 5693063:
                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493745 else 0
                                            _a = r11 & 4294967295
                                            cf = 1 if _a < 10098 else 0
                                            rcx = 1 if _a ^ 2147483648 < 2147493746 else 0
                                            r13 = (rcx << 3) - rcx & 4294967295
                                            rax = rax + (rax << 1) & 4294967295
                                            r13 = r13 - rax + rdi & 4294967295
                                            rdi = rdi + rcx & 4294967295
                                            _v = rdi
                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                            rax = _v & 18446744073709551615
                                            rcx = 5693063
                                            rax = rax + 5693063 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        elif rip == 5693130:
                                            r13 = r13 - 707 & 4294967295
                                            r8 = r8 & 4294967295 ^ 4024428462
                                            r9 = r9 & 3753889628
                                            rax = r9 + r8 + 270548261 & 4294967295
                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                            rax = rax - rcx & 4294967295
                                            rcx = 1096864
                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                            rax = rax >> 14 & 65535 ^ 48765
                                            rcx = -(rax + rax & 121364) & 4294967295
                                            rax = rax + rcx + 907472138 & 4294967295 ^ 381593192
                                            rcx = -(rax + rax & 1094886358) & 4294967295
                                            rax = rax + rcx + 636572139 & 4294967295 ^ 89740293
                                            rcx = f_872
                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                            rax = rax ^ 1548011132
                                            rcx = 2523008
                                            rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rax + 2523008) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                            rcx = rax
                                            rcx = rcx & -256 | (rcx & 255) >> 1
                                            rcx = rcx & -256 | rcx & 255 ^ rax & 255
                                            rax = rax & -256 | (rax & 255) >> 5
                                            rcx = rcx & -256 | rcx & 255 ^ rax & 255
                                            rcx = rcx & -256 | rcx & 255 ^ 143
                                            rax = rcx & 255
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5709653
                                                break
                                            rcx = rax + rax & 26
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5709659
                                                break
                                            rcx = -rcx & 4294967295
                                            rax = rax + rcx + 1548011021 & 4294967295
                                            steps += 1
                                            rip = 5714666
                                        else:
                                            raise KeyError(rip)
                            else:
                                if rip == 5693551:
                                    rdx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493698 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10051 else 0
                                    rsi = 1 if _a ^ 2147483648 < 2147493699 else 0
                                    rcx = rsi + (rsi << 1) & 4294967295
                                    rdx = rdx << 2 & 4294967295
                                    rcx = rcx - rdx + rax & 4294967295
                                    rax = rax + rsi & 4294967295
                                    _v = rax
                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rax = _v & 18446744073709551615
                                    rdx = 5693551
                                    rax = rax + 5693551 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                elif rip == 5693354:
                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493639 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 9992 else 0
                                    rdx = 1 if _a ^ 2147483648 < 2147493640 else 0
                                    rsi = rdx + (rdx << 2) & 4294967295
                                    rax = rax + (rax << 1) & 4294967295
                                    r13 = rax + (rsi << 1) + rcx & 4294967295
                                    rcx = rcx + rdx & 4294967295
                                    _v = rcx
                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rax = _v & 18446744073709551615
                                    rcx = 5693354
                                    rax = rax + 5693354 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                elif rip == 5693415:
                                    r13 = r13 - 1013 & 4294967295
                                    r8 = r8 & 4294967295 ^ 2061367999
                                    r9 = r9 & 4122735998
                                    rax = r9 + r8 - 2061358572 & 4294967295
                                    rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                    rax = rax - rcx & 4294967295
                                    rcx = 1096864
                                    rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                    rcx = rax ^ 474269197
                                    rax = rax ^ 1073741824
                                    rax = (rax >> 30 | rcx << 2) & 4294967295
                                    rcx = rax & 65535
                                    rax = rax >> 16 ^ 33250
                                    rdx = f_872
                                    rcx = rcx ^ 42121
                                    rcx = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                    rdx = 1548011021
                                    rax = rax ^ 1548011021
                                    rcx = rcx & -256 | rcx & 255 ^ 13
                                    rax = rax >> (rcx & 31) & 4294967295
                                    rcx = rax + rax & 3096022042
                                    steps += 1
                                    if steps >= max_steps:
                                        rip = 5709659
                                        break
                                    rcx = -rcx & 4294967295
                                    rax = rax + rcx + 1548011021 & 4294967295
                                    steps += 1
                                    rip = 5714666
                                else:
                                    raise KeyError(rip)
                        else:
                            if rip == 5694420:
                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493718 else 0
                                _a = r11 & 4294967295
                                cf = 1 if _a < 10071 else 0
                                rcx = 1 if _a ^ 2147483648 < 2147493719 else 0
                                rdx = rcx + (rcx + (rcx << 3) << 1) & 4294967295
                                rax = rax + (rax << 2) + rdx + rbx & 4294967295
                                rbx = rbx + rcx & 4294967295
                                _v = rbx
                                rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                rcx = _v & 18446744073709551615
                                rdx = 5694420
                                rcx = rcx + 5694420 & 18446744073709551615
                                steps += 1
                                rip = rcx
                            else:
                                if rip == 5693769:
                                    rdx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493670 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10023 else 0
                                    rsi = 1 if _a ^ 2147483648 < 2147493671 else 0
                                    rbx = rsi << 4 & 4294967295
                                    rdx = rdx + (rdx << 3) & 4294967295
                                    rbx = rbx - rdx + rax & 4294967295
                                    rax = rax + rsi & 4294967295
                                    _v = rax
                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rax = _v & 18446744073709551615
                                    rdx = 5693769
                                    rax = rax + 5693769 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip == 5695072:
                                        rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493755 else 0
                                        _a = r11 & 4294967295
                                        cf = 1 if _a < 10108 else 0
                                        rdx = 1 if _a ^ 2147483648 < 2147493756 else 0
                                        rsi = rdx + (rdx << 2) & 4294967295
                                        rbx = rsi + (rsi << 2) + rdx & 4294967295
                                        rax = rax << 2 & 4294967295
                                        rbx = rbx - rax + rcx & 4294967295
                                        rcx = rcx + rdx & 4294967295
                                        _v = rcx
                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                        rax = _v & 18446744073709551615
                                        rcx = 5695072
                                        rax = rax + 5695072 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5694284:
                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493655 else 0
                                            _a = r11 & 4294967295
                                            cf = 1 if _a < 10008 else 0
                                            rcx = 1 if _a ^ 2147483648 < 2147493656 else 0
                                            rdx = rcx + (rcx << 2) & 4294967295
                                            rax = rax + rax + (rdx << 1) + rdi & 4294967295
                                            rdi = rdi + rcx & 4294967295
                                            _v = rdi
                                            rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                            rcx = _v & 18446744073709551615
                                            rdx = 5694284
                                            rcx = rcx + 5694284 & 18446744073709551615
                                            steps += 1
                                            rip = rcx
                                        else:
                                            if rip == 5694341:
                                                rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493653 else 0
                                                _a = r11 & 4294967295
                                                cf = 1 if _a < 10006 else 0
                                                rdx = 1 if _a ^ 2147483648 < 2147493654 else 0
                                                rsi = rdx * 4294966338 & 4294967295
                                                rcx = rcx + (rcx << 1) & 4294967295
                                                r13 = rsi + (rcx << 2) + rax & 4294967295
                                                rax = rax + rdx & 4294967295
                                                _v = rax
                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                rax = _v & 18446744073709551615
                                                rcx = 5694341
                                                rax = rax + 5694341 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip < 5694036:
                                                    if rip == 5693827:
                                                        r13 = 1 if r11 & 4294967295 ^ 2147483648 > 2147493667 else 0
                                                        _a = r11 & 4294967295
                                                        cf = 1 if _a < 10020 else 0
                                                        rax = 1 if _a ^ 2147483648 < 2147493668 else 0
                                                        r13 = r13 + r13 - rax + rbx & 4294967295
                                                        rbx = rbx + rax & 4294967295
                                                        _v = rbx
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                        rax = _v & 18446744073709551615
                                                        rcx = 5693827
                                                        rax = rax + 5693827 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5693607:
                                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493696 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10049 else 0
                                                            rdx = 1 if _a ^ 2147483648 < 2147493697 else 0
                                                            rsi = rdx + (rdx << 1) & 4294967295
                                                            rax = rax + (rax << 3) & 4294967295
                                                            rbx = rax + (rsi << 2) + rcx & 4294967295
                                                            rcx = rcx + rdx & 4294967295
                                                            _v = rcx
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rax = _v & 18446744073709551615
                                                            rcx = 5693607
                                                            rax = rax + 5693607 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5693885:
                                                            r13 = r13 - 925 & 4294967295
                                                            r8 = r8 & 4294967295 ^ 750911327
                                                            r9 = r9 & 1501822654
                                                            rax = r9 + r8 - 750901900 & 4294967295
                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            rax = rax - rcx & 4294967295
                                                            rcx = 1096864
                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                            rax = rax >> 14 & 65535 ^ 56898
                                                            rcx = -(rax + rax & 128994) & 4294967295
                                                            rax = rax + rcx + 69401585 & 4294967295 ^ 1344951728
                                                            rcx = -(rax + rax & 134302392) & 4294967295
                                                            rax = rax + rcx + 611624284 & 4294967295 ^ 1887184302
                                                            rcx = f_872
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rax = rax ^ 1548011021
                                                            rcx = f_1352
                                                            rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + rax) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5709653
                                                                break
                                                            rcx = rax + rax & 26
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5709659
                                                                break
                                                            rcx = -rcx & 4294967295
                                                            rax = rax + rcx + 1548011021 & 4294967295
                                                            steps += 1
                                                            rip = 5714666
                                                        elif rip == 5693665:
                                                            rbx = rbx - 831 & 4294967295
                                                            r8 = r8 & 4294967295 ^ 3213589359
                                                            r9 = r9 & 2132211422
                                                            rax = r9 + r8 + 1081387364 & 4294967295
                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            rax = rax - rcx & 4294967295
                                                            rcx = 1096864
                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                            rcx = f_872
                                                            r10 = r10 - 1743780722 & 4294967295
                                                            rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rax = rax >> 14 & 65535 ^ 61681
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rcx = f_3416
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5702505
                                                                break
                                                            rdx = rdx ^ 1548011021
                                                            _ma = rcx + (rdx << 2) & 18446744073709551615
                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                            else:
                                                                wrmem(_ma, 4, (rax & 0xffffffff))
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5714828
                                                                break
                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                            rax = 0
                                                            rdx = 0
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5714856
                                                                break
                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                break
                                                            _a = rcx & 4294967295
                                                            cf = 1 if _a < 1547979718 else 0
                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                            rsi = rdx * 665 & 4294967295
                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                            rax = rbx + rdx + 660 & 4294967295
                                                            _v = rax
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            rdx = 1345152
                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v & 18446744073709551615
                                                            rdx = 5714828
                                                            rax = rax + 5714828 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            raise KeyError(rip)
                                                else:
                                                    if rip == 5694481:
                                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493710 else 0
                                                        _a = r11 & 4294967295
                                                        cf = 1 if _a < 10063 else 0
                                                        rdx = 1 if _a ^ 2147483648 < 2147493711 else 0
                                                        rcx = (rcx << 2) + (rdx << 1) & 4294967295
                                                        rbx = rax - rcx & 4294967295
                                                        rax = rax + rdx & 4294967295
                                                        _v = rax
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                        rax = _v & 18446744073709551615
                                                        rcx = 5694481
                                                        rax = rax + 5694481 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip < 5694404:
                                                            if rip == 5694036:
                                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493740 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 10093 else 0
                                                                rsi = 1 if _a ^ 2147483648 < 2147493741 else 0
                                                                rcx = (rsi << 4) - rsi - rsi & 4294967295
                                                                rax = rax + rax & 4294967295
                                                                rax = rax + (rax << 1) & 4294967295
                                                                rcx = rcx - rax + rdi & 4294967295
                                                                rdi = rdi + rsi & 4294967295
                                                                _v = rdi
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                rax = _v & 18446744073709551615
                                                                rdx = 5694036
                                                                rax = rax + 5694036 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            elif rip == 5694101:
                                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493738 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 10091 else 0
                                                                rdx = 1 if _a ^ 2147483648 < 2147493739 else 0
                                                                rsi = rdx + (rdx << 3) & 4294967295
                                                                rbx = rsi + (rax << 1) + rcx & 4294967295
                                                                rcx = rcx + rdx & 4294967295
                                                                _v = rcx
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                rax = _v & 18446744073709551615
                                                                rcx = 5694101
                                                                rax = rax + 5694101 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            elif rip == 5694157:
                                                                rbx = rbx - 737 & 4294967295
                                                                r8 = r8 & 4294967295 ^ 4025941166
                                                                r9 = r9 & 3756915036
                                                                rax = r9 + r8 + 269035557 & 4294967295
                                                                rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                rax = rax - rcx & 4294967295
                                                                rcx = 1096864
                                                                rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                rcx = f_872
                                                                r10 = r10 - 1743780722 & 4294967295
                                                                rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                rax = rax >> 14 & 65535 ^ 28947
                                                                rsi = -(rax + rax & 81774) & 4294967295
                                                                rax = rax + rsi + 336043959 & 4294967295 ^ 336010837
                                                                rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                rcx = f_3424
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5702505
                                                                    break
                                                                rdx = rdx ^ 1548011021
                                                                _ma = rcx + (rdx << 2) & 18446744073709551615
                                                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                    vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                else:
                                                                    wrmem(_ma, 4, (rax & 0xffffffff))
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714828
                                                                    break
                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                rax = 0
                                                                rdx = 0
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714856
                                                                    break
                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                    break
                                                                _a = rcx & 4294967295
                                                                cf = 1 if _a < 1547979718 else 0
                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                rsi = rdx * 665 & 4294967295
                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                rax = rbx + rdx + 660 & 4294967295
                                                                _v = rax
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                rdx = 1345152
                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v & 18446744073709551615
                                                                rdx = 5714828
                                                                rax = rax + 5714828 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                raise KeyError(rip)
                                                        else:
                                                            if rip == 5694733:
                                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493684 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 10037 else 0
                                                                rdx = 1 if _a ^ 2147483648 < 2147493685 else 0
                                                                rsi = rdx << 4 & 4294967295 | rdx
                                                                rdi = rax + (rax << 2) & 4294967295
                                                                rax = rax + (rdi << 1) + rsi + rcx & 4294967295
                                                                rcx = rcx + rdx & 4294967295
                                                                _v = rcx
                                                                rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                rcx = _v & 18446744073709551615
                                                                rdx = 5694733
                                                                rcx = rcx + 5694733 & 18446744073709551615
                                                                steps += 1
                                                                rip = rcx
                                                            else:
                                                                if rip == 5694537:
                                                                    rbx = rbx - 784 & 4294967295
                                                                    rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                    rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                                                    rcx = rax * 9427 & 4294967295 ^ 4022320556
                                                                    rax = (rax * 18854 & 3749673816) + rcx + 272646740 & 4294967295
                                                                    rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                    rax = rax - rcx & 4294967295
                                                                    rcx = 1096864
                                                                    rdx = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                    rcx = f_872
                                                                    r10 = r10 - 1743780722 & 4294967295
                                                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rdx = rdx >> 14 & 65535 ^ 53514
                                                                    rsi = -(rdx + rdx & 103470) & 4294967295
                                                                    rdx = rdx + rsi + 1306970647 & 4294967295 ^ 804801047
                                                                    rsi = -(rdx + rdx & 68096712) & 4294967295
                                                                    rdx = rdx + rsi + 388467044 & 4294967295 ^ 1966680223
                                                                    rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    f_212 = f_212 & 18446744069414584320 | rcx
                                                                    rdx = f_3504
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714161
                                                                        break
                                                                    rax = rax ^ 1548011021
                                                                    _ma = rdx + (rax << 2) & 18446744073709551615
                                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                        vreg[(_ma - 1075838976) >> 2] = (rcx & 0xffffffff)
                                                                    else:
                                                                        wrmem(_ma, 4, (rcx & 0xffffffff))
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714828
                                                                        break
                                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                                    rax = 0
                                                                    rdx = 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714856
                                                                        break
                                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                        break
                                                                    _a = rcx & 4294967295
                                                                    cf = 1 if _a < 1547979718 else 0
                                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                    rsi = rdx * 665 & 4294967295
                                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                                    rax = rbx + rdx + 660 & 4294967295
                                                                    _v = rax
                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                    rdx = 1345152
                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v & 18446744073709551615
                                                                    rdx = 5714828
                                                                    rax = rax + 5714828 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                else:
                                                                    if rip == 5694797:
                                                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493682 else 0
                                                                        _a = r11 & 4294967295
                                                                        cf = 1 if _a < 10035 else 0
                                                                        rdx = 1 if _a ^ 2147483648 < 2147493683 else 0
                                                                        rsi = rdx * 4294966422 & 4294967295
                                                                        rcx = rcx + (rcx << 1) & 4294967295
                                                                        r13 = rsi + (rcx << 1) + rax & 4294967295
                                                                        rax = rax + rdx & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5694797
                                                                        rax = rax + 5694797 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        if rip == 5694857:
                                                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493683 else 0
                                                                            _a = r11 & 4294967295
                                                                            cf = 1 if _a < 10036 else 0
                                                                            rcx = 1 if _a ^ 2147483648 < 2147493684 else 0
                                                                            rax = rax + (rcx << 1) & 4294967295
                                                                            rbx = r13 - rax & 4294967295
                                                                            r13 = r13 + rcx & 4294967295
                                                                            _v = r13
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rcx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rcx = 5694857
                                                                            rax = rax + 5694857 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            if rip == 5694404:
                                                                                cf = 1 if f_3424 & 4294967295 < 1 else 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5713679
                                                                                    break
                                                                                rax = 1548011021
                                                                                rax = 1548011021 - cf & 4294967295
                                                                                steps += 1
                                                                                rip = 5714666
                                                                            elif rip == 5694921:
                                                                                rbx = rbx - 878 & 4294967295
                                                                                r8 = r8 & 4294967295 ^ 3193666290
                                                                                r9 = r9 & 2092365284
                                                                                rax = r9 + r8 + 1101310433 & 4294967295
                                                                                rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                                rax = rax - rcx & 4294967295
                                                                                rcx = 1096864
                                                                                rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                                rax = rax >> 14 & 65535 ^ 60066
                                                                                rcx = -(rax + rax & 29324) & 4294967295
                                                                                rax = rax + rcx + 473184582 & 4294967295 ^ 154577222
                                                                                rcx = -(rax + rax & 587962) & 4294967295
                                                                                rax = rax + rcx + 40139869 & 4294967295
                                                                                rcx = f_872
                                                                                rax = rax ^ 392623630
                                                                                rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                                rdi = rdi ^ 1548011021
                                                                                rax = alloc(rdi)
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5695058
                                                                                    break
                                                                                f_3656 = rax
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5695058:
                                                                                f_3656 = rax
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            else:
                                                                                raise KeyError(rip)
                    else:
                        if rip < 5698143:
                            if rip < 5696713:
                                if rip < 5695262:
                                    if rip == 5695134:
                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493753 else 0
                                        _a = r11 & 4294967295
                                        cf = 1 if _a < 10106 else 0
                                        rax = 1 if _a ^ 2147483648 < 2147493754 else 0
                                        rdi = rax << 2
                                        rdi = rdi + (rdi << 1) & 4294967295
                                        rcx = (rcx + rcx & 4294967295 | rdi) + rbx & 4294967295
                                        rax = rax + rbx & 4294967295
                                        _v = rax
                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                        rax = _v & 18446744073709551615
                                        rdx = 5695134
                                        rax = rax + 5695134 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    elif rip == 5695197:
                                        rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493752 else 0
                                        _a = r11 & 4294967295
                                        cf = 1 if _a < 10105 else 0
                                        rdx = 1 if _a ^ 2147483648 < 2147493753 else 0
                                        r13 = rdx << 2
                                        rax = rax + (rax << 1) & 4294967295
                                        r13 = r13 - rax + rcx & 4294967295
                                        rdx = rdx + rcx & 4294967295
                                        _v = rdx
                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                        rax = _v & 18446744073709551615
                                        rcx = 5695197
                                        rax = rax + 5695197 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        raise KeyError(rip)
                                else:
                                    if rip == 5695262:
                                        r13 = r13 - 687 & 4294967295
                                        r8 = r8 & 4294967295 ^ 4265999333
                                        r9 = r9 & 4237031370
                                        rax = r9 + r8 + 28977390 & 4294967295
                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                        rax = rax - rcx & 4294967295
                                        rcx = -(rax + rax & 101402) & 4294967295
                                        rax = rax + rcx + 1548011021 & 4294967295 ^ 1548011021
                                        rcx = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                        rax = rcx >> 30
                                        rcx = rcx << 2 & 4294967295 ^ 1897076788
                                        rdx = -(rcx + rcx & 3096022040) & 4294967295
                                        rcx = rcx + rdx + 1548011021 & 4294967295 ^ 1548011021
                                        rax = (rax | rcx) ^ 1
                                        rdx = rax & 2066216415
                                        rcx = rcx & 841233496 ^ rdx
                                        rcx = -(rcx + rcx) & 4294967295
                                        rax = rax + rcx + 1224982919 & 4294967295
                                        rcx = rax & 65535
                                        rax = rax >> 16 ^ 51425
                                        rcx = rcx ^ 25870
                                        rdx = f_872
                                        rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                        _a = rax
                                        _b = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                        rsi = 1 if _a == _b else 0
                                        rsi = rsi ^ 1548011021
                                        r10 = r10 - 1743780722 & 4294967295
                                        _ma = rdx + (r10 << 2) & 18446744073709551615
                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                            vreg[(_ma - 1075838976) >> 2] = rsi
                                        else:
                                            wrmem(_ma, 4, rsi)
                                        rbx = r13
                                        steps += 1
                                        if steps >= max_steps:
                                            rip = 5714828
                                            break
                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                        rcx = r14 + rax + 1548011023 & 4294967295
                                        rax = 0
                                        rdx = 0
                                        steps += 1
                                        if steps >= max_steps:
                                            rip = 5714856
                                            break
                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                            break
                                        _a = rcx & 4294967295
                                        cf = 1 if _a < 1547979718 else 0
                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                        rsi = rdx * 665 & 4294967295
                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                        rax = rbx + rdx + 660 & 4294967295
                                        _v = rax
                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        rdx = 1345152
                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v & 18446744073709551615
                                        rdx = 5714828
                                        rax = rax + 5714828 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5696588:
                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493650 else 0
                                            _a = r11 & 4294967295
                                            cf = 1 if _a < 10003 else 0
                                            rdx = 1 if _a ^ 2147483648 < 2147493651 else 0
                                            rsi = rdx + (rdx << 1) & 4294967295
                                            rax = rax + (rax << 2) & 4294967295
                                            rax = rax + rax + (rsi << 1) + rcx & 4294967295
                                            rcx = rcx + rdx & 4294967295
                                            _v = rcx
                                            rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                            rcx = _v & 18446744073709551615
                                            rdx = 5696588
                                            rcx = rcx + 5696588 & 18446744073709551615
                                            steps += 1
                                            rip = rcx
                                        else:
                                            if rip == 5696649:
                                                rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493649 else 0
                                                _a = r11 & 4294967295
                                                cf = 1 if _a < 10002 else 0
                                                rdx = 1 if _a ^ 2147483648 < 2147493650 else 0
                                                rsi = rdx + rdx & 4294967295
                                                r13 = rcx * 4294966318 - rsi + rax & 4294967295
                                                rdx = rdx + rax & 4294967295
                                                _v = rdx
                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                rax = _v & 18446744073709551615
                                                rcx = 5696649
                                                rax = rax + 5696649 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5696030:
                                                    rdx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493664 else 0
                                                    _a = r11 & 4294967295
                                                    cf = 1 if _a < 10017 else 0
                                                    rsi = 1 if _a ^ 2147483648 < 2147493665 else 0
                                                    rax = rsi + rsi & 4294967295
                                                    rdx = rdx << 2 & 4294967295
                                                    rax = rax - rdx + rdi & 4294967295
                                                    rsi = rsi + rdi & 4294967295
                                                    _v = rsi
                                                    rdx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                    rdx = _v & 18446744073709551615
                                                    rsi = 5696030
                                                    rdx = rdx + 5696030 & 18446744073709551615
                                                    steps += 1
                                                    rip = rdx
                                                else:
                                                    if rip < 5696087:
                                                        if rip == 5695478:
                                                            rsi = 1 if r11 & 4294967295 ^ 2147483648 > 2147493636 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 9989 else 0
                                                            rdi = 1 if _a ^ 2147483648 < 2147493637 else 0
                                                            rax = rdi + rdi & 4294967295
                                                            rax = rax + (rax << 1) & 4294967295
                                                            rsi = rsi + (rsi << 2) & 4294967295
                                                            rax = rax - rsi + rcx & 4294967295
                                                            rdi = rdi + rcx & 4294967295
                                                            _v = rdi
                                                            rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rcx = _v & 18446744073709551615
                                                            rdx = 5695478
                                                            rcx = rcx + 5695478 & 18446744073709551615
                                                            steps += 1
                                                            rip = rcx
                                                        else:
                                                            if rip == 5695539:
                                                                rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493635 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 9988 else 0
                                                                rdx = 1 if _a ^ 2147483648 < 2147493636 else 0
                                                                rcx = rdx + (rcx << 2) & 4294967295
                                                                r13 = rax - rcx & 4294967295
                                                                rax = rax + rdx & 4294967295
                                                                _v = rax
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                rax = _v & 18446744073709551615
                                                                rcx = 5695539
                                                                rax = rax + 5695539 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip == 5695756:
                                                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493693 else 0
                                                                    _a = r11 & 4294967295
                                                                    cf = 1 if _a < 10046 else 0
                                                                    rsi = 1 if _a ^ 2147483648 < 2147493694 else 0
                                                                    rax = (rax << 2) + (rsi << 3) + rcx & 4294967295
                                                                    rcx = rcx + rsi & 4294967295
                                                                    _v = rcx
                                                                    rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                    rcx = _v & 18446744073709551615
                                                                    rdx = 5695756
                                                                    rcx = rcx + 5695756 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rcx
                                                                else:
                                                                    if rip == 5695811:
                                                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493692 else 0
                                                                        _a = r11 & 4294967295
                                                                        cf = 1 if _a < 10045 else 0
                                                                        rdx = 1 if _a ^ 2147483648 < 2147493693 else 0
                                                                        rsi = (rcx << 3) - rcx & 4294967295
                                                                        r15 = rsi + (rdx << 2) + rax & 4294967295
                                                                        rax = rax + rdx & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5695811
                                                                        rax = rax + 5695811 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5695874:
                                                                        r15 = r15 - 848 & 4294967295
                                                                        r8 = r8 & 4294967295 ^ 534695773
                                                                        r9 = r9 & 1069391546
                                                                        rax = r9 + r8 - 534686346 & 4294967295
                                                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                        rax = rax - rcx & 4294967295
                                                                        rcx = 1096864
                                                                        rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                        rax = rax >> 14 & 65535 ^ 16074
                                                                        rcx = -(rax + rax & 117266) & 4294967295
                                                                        rax = rax + rcx + 902227209 & 4294967295 ^ 399961345
                                                                        rcx = -(rax + rax & 67497166) & 4294967295
                                                                        rax = rax + rcx + 1468462695 & 4294967295
                                                                        rcx = f_872
                                                                        rax = rax ^ 1972777044
                                                                        rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        rdi = rdi ^ 1548011021
                                                                        rax = alloc(rdi)
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5696012
                                                                            break
                                                                        f_3344 = rax
                                                                        rbx = r15
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5696012:
                                                                        f_3344 = rax
                                                                        rbx = r15
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                                    else:
                                                        if rip == 5696087:
                                                            rsi = 1 if r11 & 4294967295 ^ 2147483648 > 2147493663 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10016 else 0
                                                            rdi = 1 if _a ^ 2147483648 < 2147493664 else 0
                                                            rbx = rdi + (rdi << 2) & 4294967295
                                                            rdx = rsi + (rsi << 1) & 4294967295
                                                            rbx = rbx - rdx + rax & 4294967295
                                                            rax = rax + rdi & 4294967295
                                                            _v = rax
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rax = _v & 18446744073709551615
                                                            rdx = 5696087
                                                            rax = rax + 5696087 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            if rip == 5696392:
                                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493735 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 10088 else 0
                                                                rdx = 1 if _a ^ 2147483648 < 2147493736 else 0
                                                                rax = rax + (rax << 2) + (rdx << 3) + rcx & 4294967295
                                                                rcx = rcx + rdx & 4294967295
                                                                _v = rcx
                                                                rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                rcx = _v & 18446744073709551615
                                                                rdx = 5696392
                                                                rcx = rcx + 5696392 & 18446744073709551615
                                                                steps += 1
                                                                rip = rcx
                                                            else:
                                                                if rip == 5696146:
                                                                    rbx = rbx - 941 & 4294967295
                                                                    rax = rcx & 1
                                                                    rdx = rax + rax - rax + 246037930 & 4294967295 ^ 648510741
                                                                    rax = rdx + rdx & 1343389746
                                                                    rdi = rdx - rax & 4294967295
                                                                    rax = -rax + rdx + 1032547929 & 4294967295
                                                                    rdx = rdi + rdi + 2065095858 & 4294967295 ^ 1425248789
                                                                    rax = rax << 2 & 4294942644 ^ 1444453268
                                                                    rcx = (rcx & 4294967295 ^ 1548011020) + rdx & 4294967295
                                                                    rax = rax + rcx - 2147471323 & 4294967295
                                                                    rcx = rax ^ 2147285819
                                                                    rax = rax & 4294769467
                                                                    rdx = rcx + (rax << 1) & 4294967295
                                                                    rax = f_872
                                                                    r10 = r10 - 1743780722 & 4294967295
                                                                    rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rdx = rdx * 9427 - 282549665 & 4294967295
                                                                    rsi = ((rdx * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                    rdx = rdx - rsi & 4294967295
                                                                    rsi = 1096864
                                                                    rdx = (_ro0_u[rdx] if rdx < _ro0_n else rdmem((1096864 + (rdx << 2)) & 0xffffffffffffffff, 4))
                                                                    rdx = rdx >> 14 & 65535 ^ 10404
                                                                    rsi = -(rdx + rdx & 16032) & 4294967295
                                                                    rdx = rdx + rsi + 542580560 & 4294967295 ^ 49565669
                                                                    rsi = -(rdx + rdx & 6957290) & 4294967295
                                                                    rdx = rdx + rsi + 1282741365 & 4294967295 ^ 1859558549
                                                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rdx = f_3368
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5708609
                                                                        break
                                                                    rcx = rcx ^ 1548011021
                                                                    _ma = rdx + (rcx << 2) & 18446744073709551615
                                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                        vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                    else:
                                                                        wrmem(_ma, 4, (rax & 0xffffffff))
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714828
                                                                        break
                                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                                    rax = 0
                                                                    rdx = 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714856
                                                                        break
                                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                        break
                                                                    _a = rcx & 4294967295
                                                                    cf = 1 if _a < 1547979718 else 0
                                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                    rsi = rdx * 665 & 4294967295
                                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                                    rax = rbx + rdx + 660 & 4294967295
                                                                    _v = rax
                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                    rdx = 1345152
                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v & 18446744073709551615
                                                                    rdx = 5714828
                                                                    rax = rax + 5714828 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                else:
                                                                    if rip == 5696448:
                                                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493734 else 0
                                                                        _a = r11 & 4294967295
                                                                        cf = 1 if _a < 10087 else 0
                                                                        rdx = 1 if _a ^ 2147483648 < 2147493735 else 0
                                                                        r15 = rdx + (rdx << 2) - rcx + rax & 4294967295
                                                                        rax = rax + rdx & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5696448
                                                                        rax = rax + 5696448 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        if rip == 5696505:
                                                                            rdi = f_3416
                                                                            rax = 0
                                                                            rcx = 0
                                                                            _t = rdi
                                                                            cf = 0
                                                                            rax = 1 if _t == 0 else 0
                                                                            rcx = 1 if _t != 0 else 0
                                                                            rax = rax + rcx & 4294967295
                                                                            rbx = rax * 4294966545 + r15 & 4294967295
                                                                            rcx = rcx + r15 & 4294967295
                                                                            _v = rcx
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rcx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rcx = 5696505
                                                                            rax = rax + 5696505 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5696566:
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5696571
                                                                                break
                                                                            f_3416 = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5696571:
                                                                            f_3416 = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            raise KeyError(rip)
                            else:
                                if rip == 5698081:
                                    rsi = 1 if r11 & 4294967295 ^ 2147483648 > 2147493700 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10053 else 0
                                    rdi = 1 if _a ^ 2147483648 < 2147493701 else 0
                                    rax = rdi + (rdi + (rdi << 2) << 1) & 4294967295
                                    rsi = rsi + (rsi << 1) & 4294967295
                                    rax = rax - rsi + rcx & 4294967295
                                    rcx = rcx + rdi & 4294967295
                                    _v = rcx
                                    rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rcx = _v & 18446744073709551615
                                    rdx = 5698081
                                    rcx = rcx + 5698081 & 18446744073709551615
                                    steps += 1
                                    rip = rcx
                                else:
                                    if rip == 5697805:
                                        rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493643 else 0
                                        _a = r11 & 4294967295
                                        cf = 1 if _a < 9996 else 0
                                        rdx = 1 if _a ^ 2147483648 < 2147493644 else 0
                                        rax = rax << 3 & 4294967295
                                        rsi = rax + (rdx << 2) & 4294967295
                                        rax = rcx - rsi & 4294967295
                                        rcx = rcx + rdx & 4294967295
                                        _v = rcx
                                        rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                        rcx = _v & 18446744073709551615
                                        rdx = 5697805
                                        rcx = rcx + 5697805 & 18446744073709551615
                                        steps += 1
                                        rip = rcx
                                    else:
                                        if rip == 5697261:
                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493679 else 0
                                            _a = r11 & 4294967295
                                            cf = 1 if _a < 10032 else 0
                                            rdx = 1 if _a ^ 2147483648 < 2147493680 else 0
                                            rsi = rdx + (rdx << 2) & 4294967295
                                            rcx = (rax << 3) - rax + rsi + rdi & 4294967295
                                            rdi = rdi + rdx & 4294967295
                                            _v = rdi
                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                            rax = _v & 18446744073709551615
                                            rdx = 5697261
                                            rax = rax + 5697261 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip == 5696713:
                                                r13 = r13 - 976 & 4294967295
                                                rax = -(r14 + r14 + 1246839234 & 3096022042) & 4294967295
                                                rax = rax + r14 - 2123536658 & 4294967295
                                                rcx = rax + rax & 4294967295 ^ 3096022042
                                                rdx = -(rcx + rcx & 2415962060) & 4294967295
                                                rcx = rcx + rdx + 1207981031 & 4294967295
                                                rdx = rcx & 3048128064 ^ 3757959581
                                                rcx = rcx + rcx & 727282816 ^ 9344
                                                rax = (rax ^ 2257819949) + rdx & 4294967295
                                                rdx = rcx + rax + 537003043 & 4294967295
                                                rax = rax + rcx & 4294967295
                                                rax = rax + rax + 1074006086 & 3096022042
                                                rdx = rdx - rax + 1548011021 & 4294967295 ^ 1548011021
                                                rax = rdx * 9427 & 4294967295 ^ 4244627423
                                                rcx = rdx * 18854 & 4194287550
                                                rax = rax + rcx + 50339873 & 4294967295
                                                rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                rax = rax - rcx & 4294967295
                                                rcx = -(rax + rax & 119562) & 4294967295
                                                rax = rax + rcx + 433514885 & 4294967295 ^ 433514885
                                                rcx = 1096864
                                                rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                rcx = rax ^ 4507149
                                                rax = rax ^ 1543503872
                                                rax = (rax >> 23 | rcx << 9) & 4294967295
                                                _v = rax
                                                rax = (_v << 25 | _v >> 7) & 4294967295
                                                rcx = rax & 65535 ^ 42121
                                                rax = rax >> 16 ^ 33250
                                                rdx = f_872
                                                rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                f_212 = f_212 & 18446744069414584320 | rax
                                                rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                rsi = 1548011021
                                                rcx = rcx ^ 1548011021
                                                rax = rax ^ 1548011021
                                                cf = 1 if rcx < rax else 0
                                                rax = 1548011021
                                                rax = 1548011021 - cf & 4294967295
                                                r10 = r10 - 1743780722 & 4294967295
                                                _ma = rdx + (r10 << 2) & 18446744073709551615
                                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                                    vreg[(_ma - 1075838976) >> 2] = rax
                                                else:
                                                    wrmem(_ma, 4, rax)
                                                rbx = r13
                                                steps += 1
                                                if steps >= max_steps:
                                                    rip = 5714828
                                                    break
                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                rax = 0
                                                rdx = 0
                                                steps += 1
                                                if steps >= max_steps:
                                                    rip = 5714856
                                                    break
                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                    break
                                                _a = rcx & 4294967295
                                                cf = 1 if _a < 1547979718 else 0
                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                rsi = rdx * 665 & 4294967295
                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                rax = rbx + rdx + 660 & 4294967295
                                                _v = rax
                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                rdx = 1345152
                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                rax = _v & 18446744073709551615
                                                rdx = 5714828
                                                rax = rax + 5714828 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5697026:
                                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493707 else 0
                                                    _a = r11 & 4294967295
                                                    cf = 1 if _a < 10060 else 0
                                                    rdx = 1 if _a ^ 2147483648 < 2147493708 else 0
                                                    rax = rax + rax & 4294967295
                                                    rax = rax + (rax << 1) & 4294967295
                                                    rsi = rax + (rdx << 3) & 4294967295
                                                    rax = rcx - rsi & 4294967295
                                                    rcx = rcx + rdx & 4294967295
                                                    _v = rcx
                                                    rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                    rcx = _v & 18446744073709551615
                                                    rdx = 5697026
                                                    rcx = rcx + 5697026 & 18446744073709551615
                                                    steps += 1
                                                    rip = rcx
                                                else:
                                                    if rip == 5697084:
                                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493706 else 0
                                                        _a = r11 & 4294967295
                                                        cf = 1 if _a < 10059 else 0
                                                        rsi = 1 if _a ^ 2147483648 < 2147493707 else 0
                                                        rdx = (rsi << 4) - rsi - rsi & 4294967295
                                                        rcx = rcx + (rcx << 2) & 4294967295
                                                        r13 = rcx + (rcx << 1) + rdx + rax & 4294967295
                                                        rax = rax + rsi & 4294967295
                                                        _v = rax
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                        rax = _v & 18446744073709551615
                                                        rcx = 5697084
                                                        rax = rax + 5697084 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5697154:
                                                            r13 = r13 - 805 & 4294967295
                                                            rax = 1 + r14 & 4294967295
                                                            rcx = rax ^ 3052920371
                                                            rax = (rcx + ((rax & 905436723) << 1)) * 9427 + 695513079 & 4294967295
                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            rax = rax - rcx & 4294967295
                                                            rcx = 1096864
                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                            rax = rax >> 14 & 65535
                                                            rcx = f_872
                                                            rax = rax ^ 61681
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            f_212 = f_212 & 18446744069414584320 | rax
                                                            rcx = f_3424
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5713827
                                                                break
                                                            rax = rax ^ 1548011021
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            steps += 1
                                                            rip = 5714666
                                                        else:
                                                            if rip == 5697863:
                                                                rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493642 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 9995 else 0
                                                                rdx = 1 if _a ^ 2147483648 < 2147493643 else 0
                                                                rcx = rcx * 4294966299 & 4294967295
                                                                r13 = rcx + (rdx << 3) + rax & 4294967295
                                                                rax = rax + rdx & 4294967295
                                                                _v = rax
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                rax = _v & 18446744073709551615
                                                                rcx = 5697863
                                                                rax = rax + 5697863 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip == 5697921:
                                                                    r13 = r13 - 1005 & 4294967295
                                                                    rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                    rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                                                    rcx = rax * 9427 & 4294967295
                                                                    rax = rax * 18854 & 3143680620
                                                                    rcx = rcx - rax + 1571840310 & 4294967295 ^ 1571840310
                                                                    rax = ((rcx * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                    rcx = rcx - rax & 4294967295
                                                                    rax = (_ro0_u[rcx] if rcx < _ro0_n else rdmem((1096864 + (rcx << 2)) & 0xffffffffffffffff, 4))
                                                                    rcx = f_872
                                                                    r10 = r10 - 1743780722 & 4294967295
                                                                    rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rax = rax >> 14 & 65535
                                                                    rsi = rax ^ 1547974396
                                                                    f_212 = f_212 & 18446744069414584320 | rsi
                                                                    rax = rax ^ 61681
                                                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    f_212 = f_212 & 18446744069414584320 | rax
                                                                    rcx = f_3344
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5713987
                                                                        break
                                                                    rdx = rdx ^ 1548011021
                                                                    _ma = rcx + (rdx << 2) & 18446744073709551615
                                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                        vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                    else:
                                                                        wrmem(_ma, 4, (rax & 0xffffffff))
                                                                    rbx = r13
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714828
                                                                        break
                                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                                    rax = 0
                                                                    rdx = 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714856
                                                                        break
                                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                        break
                                                                    _a = rcx & 4294967295
                                                                    cf = 1 if _a < 1547979718 else 0
                                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                    rsi = rdx * 665 & 4294967295
                                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                                    rax = rbx + rdx + 660 & 4294967295
                                                                    _v = rax
                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                    rdx = 1345152
                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v & 18446744073709551615
                                                                    rdx = 5714828
                                                                    rax = rax + 5714828 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                else:
                                                                    if rip < 5697597:
                                                                        if rip == 5697325:
                                                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493678 else 0
                                                                            _a = r11 & 4294967295
                                                                            cf = 1 if _a < 10031 else 0
                                                                            rdi = 1 if _a ^ 2147483648 < 2147493679 else 0
                                                                            rdx = rdi + (rdi + (rdi << 2) << 1) & 4294967295
                                                                            rbx = rax + (rax << 2) + rdx + rcx & 4294967295
                                                                            rcx = rcx + rdi & 4294967295
                                                                            _v = rcx
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                            rax = _v & 18446744073709551615
                                                                            rcx = 5697325
                                                                            rax = rax + 5697325 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5697387:
                                                                            rbx = rbx - 899 & 4294967295
                                                                            r8 = r8 & 4294967295 ^ 3154114559
                                                                            r9 = (r9 & 2013261822) + r8 & 4294967295
                                                                            rax = r9 + r9 - 2013242968 & 3096022042
                                                                            r9 = r9 - rax - 1606094111 & 4294967295 ^ 1548011021
                                                                            rax = ((r9 * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                            r9 = r9 - rax & 4294967295
                                                                            rax = r9 + r9 & 101402
                                                                            r9 = r9 - rax + 1548011021 & 4294967295 ^ 1548011021
                                                                            rax = (_ro0_u[r9] if r9 < _ro0_n else rdmem((1096864 + (r9 << 2)) & 0xffffffffffffffff, 4))
                                                                            rax = rax >> 14 & 65535 ^ 27406
                                                                            rcx = -(rax + rax & 15820) & 4294967295
                                                                            rax = rax + rcx + 1402216166 & 4294967295 ^ 311826162
                                                                            rcx = -(rax + rax & 2181130992) & 4294967295
                                                                            rax = rax + rcx + 1568716152 & 4294967295
                                                                            rcx = f_872
                                                                            rax = rax ^ 478291603
                                                                            rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                            f_212 = f_212 & 18446744069414584320 | rdi
                                                                            rdi = rdi ^ 1548011021
                                                                            rax = alloc(rdi)
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5697583
                                                                                break
                                                                            f_3688 = rax
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5697583:
                                                                            f_3688 = rax
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            raise KeyError(rip)
                                                                    else:
                                                                        if rip == 5697597:
                                                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493749 else 0
                                                                            _a = r11 & 4294967295
                                                                            cf = 1 if _a < 10102 else 0
                                                                            rcx = 1 if _a ^ 2147483648 < 2147493750 else 0
                                                                            rsi = rcx + (rcx << 2) & 4294967295
                                                                            rbx = rax << 3
                                                                            rax = rax - rbx + (rsi << 1) + rdi & 4294967295
                                                                            rdi = rdi + rcx & 4294967295
                                                                            _v = rdi
                                                                            rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                            rcx = _v & 18446744073709551615
                                                                            rdx = 5697597
                                                                            rcx = rcx + 5697597 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rcx
                                                                        else:
                                                                            if rip == 5697662:
                                                                                rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493748 else 0
                                                                                _a = r11 & 4294967295
                                                                                cf = 1 if _a < 10101 else 0
                                                                                rdx = 1 if _a ^ 2147483648 < 2147493749 else 0
                                                                                rcx = rcx * 4294966601 & 4294967295
                                                                                r13 = rcx + (rdx << 3) + rax & 4294967295
                                                                                rax = rax + rdx & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                                rax = _v & 18446744073709551615
                                                                                rcx = 5697662
                                                                                rax = rax + 5697662 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            else:
                                                                                if rip == 5697720:
                                                                                    rdi = f_3568
                                                                                    rax = 0
                                                                                    rcx = 0
                                                                                    _t = rdi
                                                                                    cf = 0
                                                                                    rax = 1 if _t == 0 else 0
                                                                                    rcx = 1 if _t != 0 else 0
                                                                                    rax = rax + rcx & 4294967295
                                                                                    rbx = rax * 4294966593 + r13 & 4294967295
                                                                                    rcx = rcx + r13 & 4294967295
                                                                                    _v = rcx
                                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                    rcx = 1345152
                                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                    rax = _v & 18446744073709551615
                                                                                    rcx = 5697720
                                                                                    rax = rax + 5697720 & 18446744073709551615
                                                                                    steps += 1
                                                                                    rip = rax
                                                                                elif rip == 5697781:
                                                                                    steps += 1
                                                                                    if steps >= max_steps:
                                                                                        rip = 5697786
                                                                                        break
                                                                                    f_3568 = 0
                                                                                    steps += 1
                                                                                    if steps >= max_steps:
                                                                                        rip = 5714828
                                                                                        break
                                                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                                                    rax = 0
                                                                                    rdx = 0
                                                                                    steps += 1
                                                                                    if steps >= max_steps:
                                                                                        rip = 5714856
                                                                                        break
                                                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                        break
                                                                                    _a = rcx & 4294967295
                                                                                    cf = 1 if _a < 1547979718 else 0
                                                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                    rsi = rdx * 665 & 4294967295
                                                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                    rax = rbx + rdx + 660 & 4294967295
                                                                                    _v = rax
                                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                    rdx = 1345152
                                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                    rax = _v & 18446744073709551615
                                                                                    rdx = 5714828
                                                                                    rax = rax + 5714828 & 18446744073709551615
                                                                                    steps += 1
                                                                                    rip = rax
                                                                                elif rip == 5697786:
                                                                                    f_3568 = 0
                                                                                    steps += 1
                                                                                    if steps >= max_steps:
                                                                                        rip = 5714828
                                                                                        break
                                                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                                                    rax = 0
                                                                                    rdx = 0
                                                                                    steps += 1
                                                                                    if steps >= max_steps:
                                                                                        rip = 5714856
                                                                                        break
                                                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                        break
                                                                                    _a = rcx & 4294967295
                                                                                    cf = 1 if _a < 1547979718 else 0
                                                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                    rsi = rdx * 665 & 4294967295
                                                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                    rax = rbx + rdx + 660 & 4294967295
                                                                                    _v = rax
                                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                    rdx = 1345152
                                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                    rax = _v & 18446744073709551615
                                                                                    rdx = 5714828
                                                                                    rax = rax + 5714828 & 18446744073709551615
                                                                                    steps += 1
                                                                                    rip = rax
                                                                                else:
                                                                                    raise KeyError(rip)
                        else:
                            if rip < 5698346:
                                if rip == 5698143:
                                    rbx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493699 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10052 else 0
                                    rcx = 1 if _a ^ 2147483648 < 2147493700 else 0
                                    rbx = (rbx << 2) - rcx + rax & 4294967295
                                    rax = rax + rcx & 4294967295
                                    _v = rax
                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rax = _v & 18446744073709551615
                                    rcx = 5698143
                                    rax = rax + 5698143 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                elif rip == 5698195:
                                    rbx = rbx - 822 & 4294967295
                                    r8 = r8 & 4294967295 ^ 3676634100
                                    r9 = (r9 & 3058300904) + r8 & 4294967295
                                    rax = r9 + r9 + 1236685246 & 3096022042
                                    r9 = r9 - rax - 2128613652 & 4294967295 ^ 1548011021
                                    rax = ((r9 * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                    r9 = r9 - rax & 4294967295
                                    rax = (_ro0_u[r9] if r9 < _ro0_n else rdmem((1096864 + (r9 << 2)) & 0xffffffffffffffff, 4))
                                    rcx = rax ^ 474269197
                                    rax = rax ^ 1073741824
                                    rax = (rax >> 30 | rcx << 2) & 4294967295
                                    rcx = rax & 65535
                                    rax = rax >> 16 ^ 33250
                                    rcx = rcx ^ 42121
                                    rdx = f_872
                                    rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                    rsi = 1548011021
                                    rcx = rcx ^ 1548011021
                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                    rax = (rax ^ 1548011021) * rcx & 4294967295
                                    steps += 1
                                    if steps >= max_steps:
                                        rip = 5708397
                                        break
                                    rcx = -(rax + rax & 3096022042) & 4294967295
                                    rax = rax + rcx + 1548011021 & 4294967295
                                    r13 = rbx & 4294967295
                                    steps += 1
                                    rip = 5714666
                                else:
                                    raise KeyError(rip)
                            else:
                                if rip == 5698346:
                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493672 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10025 else 0
                                    rdx = 1 if _a ^ 2147483648 < 2147493673 else 0
                                    rsi = (rdx << 4) - rdx - rdx & 4294967295
                                    rdi = (rax << 3) - rax + rsi + rbx & 4294967295
                                    rbx = rbx + rdx & 4294967295
                                    _v = rbx
                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rax = _v & 18446744073709551615
                                    rdx = 5698346
                                    rax = rax + 5698346 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                elif rip == 5698415:
                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493671 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10024 else 0
                                    rdx = 1 if _a ^ 2147483648 < 2147493672 else 0
                                    rax = rax + (rax << 1) + (rdx << 1) + rdi & 4294967295
                                    rdi = rdi + rdx & 4294967295
                                    _v = rdi
                                    rdx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rdx = _v & 18446744073709551615
                                    rsi = 5698415
                                    rdx = rdx + 5698415 & 18446744073709551615
                                    steps += 1
                                    rip = rdx
                                else:
                                    raise KeyError(rip)
                else:
                    if rip < 5712850:
                        if rip < 5699345:
                            if rip < 5699224:
                                if rip == 5698470:
                                    rdx = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                    rdx = rdx + r14 + 1548011022 & 4294967295 ^ 1548011021
                                    rdi = rdx * 9427 & 4294967295
                                    rdx = rdx * 18854 & 3096022042
                                    rdi = rdi - rdx + 1548011021 & 4294967295
                                    rdx = f_872
                                    rdi = rdi ^ 1548011021
                                    rsi = ((rdi * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                    rdi = rdi - rsi & 4294967295
                                    rsi = rdi + rdi & 101402
                                    rdi = rdi - rsi + 1548011021 & 4294967295 ^ 1548011021
                                    rsi = (_ro0_u[rdi] if rdi < _ro0_n else rdmem((1096864 + (rdi << 2)) & 0xffffffffffffffff, 4))
                                    rsi = rsi << 2 & 4294967295 ^ 1897076788
                                    rdi = -(rsi + rsi & 3096022040) & 4294967295
                                    rsi = rsi + rdi + 1548011021 & 4294967295
                                    rdi = rsi ^ 1548011020
                                    rsi = (rsi + rsi & 1261837296 ^ 4160747503) + rdi & 4294967295
                                    rsi = (rsi + 630918649 & 4294967295) >> 16 ^ 42105
                                    _a = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rsi << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                    cf = 1 if _a < 1548011021 else 0
                                    steps += 1
                                    rip = (5698678 if _a != 1548011021 else 5698667)
                                else:
                                    if rip == 5698667:
                                        r10 = r10 - 1743780722 & 4294967295
                                        rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                        steps += 1
                                        if steps >= max_steps:
                                            rip = 5698678
                                            break
                                        rax = rax - 917 & 4294967295
                                        rcx = rcx & 4294967295 ^ 1548011021
                                        rbx = rax
                                        r14 = rcx
                                        steps += 1
                                        if steps >= max_steps:
                                            rip = 5714828
                                            break
                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                        rcx = r14 + rax + 1548011023 & 4294967295
                                        rax = 0
                                        rdx = 0
                                        steps += 1
                                        if steps >= max_steps:
                                            rip = 5714856
                                            break
                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                            break
                                        _a = rcx & 4294967295
                                        cf = 1 if _a < 1547979718 else 0
                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                        rsi = rdx * 665 & 4294967295
                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                        rax = rbx + rdx + 660 & 4294967295
                                        _v = rax
                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        rdx = 1345152
                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v & 18446744073709551615
                                        rdx = 5714828
                                        rax = rax + 5714828 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5698678:
                                            rax = rax - 917 & 4294967295
                                            rcx = rcx & 4294967295 ^ 1548011021
                                            rbx = rax
                                            r14 = rcx
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5714828
                                                break
                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                            rcx = r14 + rax + 1548011023 & 4294967295
                                            rax = 0
                                            rdx = 0
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5714856
                                                break
                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                break
                                            _a = rcx & 4294967295
                                            cf = 1 if _a < 1547979718 else 0
                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                            rsi = rdx * 665 & 4294967295
                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                            rax = rbx + rdx + 660 & 4294967295
                                            _v = rax
                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                            rdx = 1345152
                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v & 18446744073709551615
                                            rdx = 5714828
                                            rax = rax + 5714828 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip == 5698921:
                                                rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493657 else 0
                                                _a = r11 & 4294967295
                                                cf = 1 if _a < 10010 else 0
                                                rsi = 1 if _a ^ 2147483648 < 2147493658 else 0
                                                rdi = rsi + (rsi + (rsi << 1) << 2) & 4294967295
                                                rdi = rdi + (rcx << 1) + rax & 4294967295
                                                rax = rax + rsi & 4294967295
                                                _v = rax
                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                rax = _v & 18446744073709551615
                                                rcx = 5698921
                                                rax = rax + 5698921 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5698978:
                                                    rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493656 else 0
                                                    _a = r11 & 4294967295
                                                    cf = 1 if _a < 10009 else 0
                                                    rax = 1 if _a ^ 2147483648 < 2147493657 else 0
                                                    rcx = rcx + rcx - rax + rdi & 4294967295
                                                    rdi = rdi + rax & 4294967295
                                                    _v = rdi
                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                    rax = _v & 18446744073709551615
                                                    rdx = 5698978
                                                    rax = rax + 5698978 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5699031:
                                                        rcx = rcx - 962 & 4294967295
                                                        r8 = r8 & 4294967295 ^ 4022065146
                                                        r9 = r9 & 3749162996
                                                        rax = r9 + r8 + 272911577 & 4294967295
                                                        rdx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                        rax = rax - rdx & 4294967295
                                                        rdx = -(rax + rax & 101402) & 4294967295
                                                        rax = rax + rdx + 1548011021 & 4294967295 ^ 1548011021
                                                        rdx = 1096864
                                                        rsi = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                        rdx = f_872
                                                        r10 = r10 - 1743780722 & 4294967295
                                                        rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                        rsi = rsi >> 14 & 65535 ^ 19801
                                                        rdi = -(rsi + rsi & 30310) & 4294967295
                                                        rsi = rsi + rdi + 3095347 & 4294967295 ^ 1641267
                                                        rdi = -(rsi + rsi & 1765388) & 4294967295
                                                        rsi = rsi + rdi + 2051897350 & 4294967295 ^ 2054944174
                                                        rdx = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rdx + (rsi << 2)) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                                        rdx = rdx & -256 | rdx & 255 ^ 126
                                                        rsi = f_3560
                                                        rax = rax ^ 1548011021
                                                        wrmem(((rsi + rax) & 0xffffffffffffffff), 1, (rdx & 0xff))
                                                        rbx = rcx
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5714828
                                                            break
                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                        rax = 0
                                                        rdx = 0
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5714856
                                                            break
                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                            break
                                                        _a = rcx & 4294967295
                                                        cf = 1 if _a < 1547979718 else 0
                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                        rsi = rdx * 665 & 4294967295
                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                        rax = rbx + rdx + 660 & 4294967295
                                                        _v = rax
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        rdx = 1345152
                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v & 18446744073709551615
                                                        rdx = 5714828
                                                        rax = rax + 5714828 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5698699:
                                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493742 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10095 else 0
                                                            rsi = 1 if _a ^ 2147483648 < 2147493743 else 0
                                                            rax = rax + rax + (rsi << 3) + rcx & 4294967295
                                                            rcx = rcx + rsi & 4294967295
                                                            _v = rcx
                                                            rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rcx = _v & 18446744073709551615
                                                            rdx = 5698699
                                                            rcx = rcx + 5698699 & 18446744073709551615
                                                            steps += 1
                                                            rip = rcx
                                                        else:
                                                            if rip == 5698752:
                                                                rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493741 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 10094 else 0
                                                                rdx = 1 if _a ^ 2147483648 < 2147493742 else 0
                                                                rsi = rdx + (rdx << 3) & 4294967295
                                                                rcx = rcx + rcx & 4294967295
                                                                rbx = rcx + (rsi << 1) + rax & 4294967295
                                                                rax = rax + rdx & 4294967295
                                                                _v = rax
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                rax = _v & 18446744073709551615
                                                                rcx = 5698752
                                                                rax = rax + 5698752 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            elif rip == 5698808:
                                                                rbx = rbx - 734 & 4294967295
                                                                r8 = r8 & 4294967295 ^ 2140059066
                                                                r9 = r9 & 4280118132
                                                                rax = r9 + r8 - 2140049639 & 4294967295
                                                                rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                rax = rax - rcx & 4294967295
                                                                rcx = 1096864
                                                                rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                rax = rax >> 14 & 65535
                                                                rcx = f_872
                                                                rax = rax ^ 61681
                                                                rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                f_212 = f_212 & 18446744069414584320 | rdi
                                                                rdi = rdi ^ 1548011021
                                                                rax = alloc(rdi)
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5698906
                                                                    break
                                                                f_3384 = rax
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714828
                                                                    break
                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                rax = 0
                                                                rdx = 0
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714856
                                                                    break
                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                    break
                                                                _a = rcx & 4294967295
                                                                cf = 1 if _a < 1547979718 else 0
                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                rsi = rdx * 665 & 4294967295
                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                rax = rbx + rdx + 660 & 4294967295
                                                                _v = rax
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                rdx = 1345152
                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v & 18446744073709551615
                                                                rdx = 5714828
                                                                rax = rax + 5714828 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            elif rip == 5698906:
                                                                f_3384 = rax
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714828
                                                                    break
                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                rax = 0
                                                                rdx = 0
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714856
                                                                    break
                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                    break
                                                                _a = rcx & 4294967295
                                                                cf = 1 if _a < 1547979718 else 0
                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                rsi = rdx * 665 & 4294967295
                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                rax = rbx + rdx + 660 & 4294967295
                                                                _v = rax
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                rdx = 1345152
                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v & 18446744073709551615
                                                                rdx = 5714828
                                                                rax = rax + 5714828 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                raise KeyError(rip)
                            else:
                                if rip == 5699224:
                                    rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493728 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10081 else 0
                                    rdx = 1 if _a ^ 2147483648 < 2147493729 else 0
                                    rsi = rcx << 3
                                    rcx = rcx - rsi + (rdx << 3) + rax & 4294967295
                                    rax = rax + rdx & 4294967295
                                    _v = rax
                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rax = _v & 18446744073709551615
                                    rdx = 5699224
                                    rax = rax + 5699224 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                elif rip == 5699285:
                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493727 else 0
                                    _a = r11 & 4294967295
                                    cf = 1 if _a < 10080 else 0
                                    rdx = 1 if _a ^ 2147483648 < 2147493728 else 0
                                    rax = rax + rax & 4294967295
                                    rax = rax + (rax << 1) + (rdx << 1) & 4294967295
                                    r13 = rcx - rax & 4294967295
                                    rcx = rcx + rdx & 4294967295
                                    _v = rcx
                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                    _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                    rax = _v & 18446744073709551615
                                    rcx = 5699285
                                    rax = rax + 5699285 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    raise KeyError(rip)
                        else:
                            if rip < 5705542:
                                if rip < 5702150:
                                    if rip == 5700786:
                                        rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493661 else 0
                                        _a = r11 & 4294967295
                                        cf = 1 if _a < 10014 else 0
                                        rdi = 1 if _a ^ 2147483648 < 2147493662 else 0
                                        rcx = rax * 4294966351 - rdi + r13 & 4294967295
                                        r13 = r13 + rdi & 4294967295
                                        _v = r13
                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        rdx = 1345152
                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v & 18446744073709551615
                                        rdx = 5700786
                                        rax = rax + 5700786 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5700852:
                                            rcx = rcx - 944 & 4294967295
                                            r8 = r8 & 4294967295 ^ 2147351545
                                            r9 = r9 & 4294703090
                                            rax = r9 + r8 - 2147342118 & 4294967295
                                            rdx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                            rax = rax - rdx & 4294967295
                                            rdx = -(rax + rax & 101402) & 4294967295
                                            rax = rax + rdx + 1548011021 & 4294967295 ^ 1548011021
                                            rdx = 1096864
                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                            rdx = rax >> 30
                                            rax = rax << 2 & 4294967295 ^ 1897076788
                                            rdi = -(rax + rax & 3096022040) + rax & 4294967295
                                            rdi = rdi + 1548011021 & 4294967295 ^ 1548011021 | rdx
                                            rax = rdi ^ 1
                                            rdi = rdi + rdi & 3678595820
                                            rax = rax - rdi + 1839297910 & 4294967295
                                            rdx = rax & 65535 ^ 34767
                                            rdi = -(rdx + rdx & 96830) & 4294967295
                                            rdx = rdx + rdi + 1656012063 & 4294967295 ^ 651619119
                                            rdi = -(rdx + rdx & 13626004) & 4294967295
                                            rdx = rdx + rdi + 427816266 & 4294967295
                                            rax = rax >> 16
                                            rdi = f_872
                                            rdx = rdx ^ 1562244426
                                            rax = rax ^ 60483
                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                            rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdi + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                            rsi = 1548011021
                                            rdx = rdx ^ 1548011021
                                            f_212 = f_212 & 18446744069414584320 | rax
                                            rax = rax ^ 1548011021 | rdx
                                            rdx = -(rax + rax & 3096022042) & 4294967295
                                            rax = rax + rdx + 1548011021 & 4294967295
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5711716
                                                break
                                            r13 = rcx & 4294967295
                                            steps += 1
                                            rip = 5714666
                                        else:
                                            if rip == 5702085:
                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493746 else 0
                                                _a = r11 & 4294967295
                                                cf = 1 if _a < 10099 else 0
                                                rcx = 1 if _a ^ 2147483648 < 2147493747 else 0
                                                rax = rax << 3 & 4294967295
                                                rdx = rax + (rcx << 1) + r13 & 4294967295
                                                r13 = r13 + rcx & 4294967295
                                                _v = r13
                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                rcx = 1345152
                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                rax = _v & 18446744073709551615
                                                rcx = 5702085
                                                rax = rax + 5702085 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip < 5699865:
                                                    if rip == 5699598:
                                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493686 else 0
                                                        _a = r11 & 4294967295
                                                        cf = 1 if _a < 10039 else 0
                                                        rdx = 1 if _a ^ 2147483648 < 2147493687 else 0
                                                        rdi = rdx << 2
                                                        rcx = rcx + rcx & 4294967295
                                                        rdi = rdi - rcx + rax & 4294967295
                                                        rdx = rdx + rax & 4294967295
                                                        _v = rdx
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                        rax = _v & 18446744073709551615
                                                        rcx = 5699598
                                                        rax = rax + 5699598 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5699658:
                                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493685 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10038 else 0
                                                            rbx = 1 if _a ^ 2147483648 < 2147493686 else 0
                                                            rcx = rax << 3
                                                            rax = rax - rcx & 4294967295
                                                            rcx = rax + (rbx << 2) + rdi & 4294967295
                                                            rdi = rdi + rbx & 4294967295
                                                            _v = rdi
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rax = _v & 18446744073709551615
                                                            rdx = 5699658
                                                            rax = rax + 5699658 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            if rip == 5699804:
                                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493757 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 10110 else 0
                                                                rcx = 1 if _a ^ 2147483648 < 2147493758 else 0
                                                                rdx = rcx + (rcx << 2) & 4294967295
                                                                rdx = rdx + (rdx << 2) + rcx & 4294967295
                                                                rax = rdx + (rax << 3) + rbx & 4294967295
                                                                rbx = rbx + rcx & 4294967295
                                                                _v = rbx
                                                                rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                rcx = _v & 18446744073709551615
                                                                rdx = 5699804
                                                                rcx = rcx + 5699804 & 18446744073709551615
                                                                steps += 1
                                                                rip = rcx
                                                            else:
                                                                if rip < 5699719:
                                                                    if rip == 5699345:
                                                                        rax = rdi & 65535
                                                                        rcx = 0
                                                                        rdx = 0
                                                                        _a = rax
                                                                        cf = 1 if _a < 10071 else 0
                                                                        rcx = 1 if _a != 10071 else 0
                                                                        rdx = 1 if _a == 10071 else 0
                                                                        rax = rdx + rdx & 4294967295
                                                                        r15 = rcx * 4294966518 - rax + r13 & 4294967295
                                                                        rdx = rdx + r13 & 4294967295
                                                                        _v = rdx
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rcx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5699345
                                                                        rax = rax + 5699345 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5699410:
                                                                        r15 = r15 - 776 & 4294967295
                                                                        rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                        rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                                                        rcx = rax * 9427 & 4294967295 ^ 2940454909
                                                                        rax = (rax * 18854 & 1585942522) + rcx + 1354512387 & 4294967295
                                                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                        rax = rax - rcx & 4294967295
                                                                        rcx = 1096864
                                                                        rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                        rax = rax >> 14 & 65535 ^ 2560
                                                                        rcx = -(rax + rax & 66780) & 4294967295
                                                                        rax = rax + rcx - 2081455506 & 4294967295 ^ 1166256751
                                                                        rcx = -(rax + rax & 2217369140) & 4294967295
                                                                        rax = rax + rcx - 1022021862 & 4294967295 ^ 91880938
                                                                        rcx = f_872
                                                                        rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        rdi = rdi ^ 1548011021
                                                                        rax = alloc(rdi)
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5699582
                                                                            break
                                                                        f_3504 = rax
                                                                        rbx = r15
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5699582:
                                                                        f_3504 = rax
                                                                        rbx = r15
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                                                else:
                                                                    if rip == 5699719:
                                                                        rdi = f_3344
                                                                        rax = 0
                                                                        rdx = 0
                                                                        _t = rdi
                                                                        cf = 0
                                                                        rax = 1 if _t == 0 else 0
                                                                        rdx = 1 if _t != 0 else 0
                                                                        rax = rax + rdx & 4294967295
                                                                        rbx = rax * 4294966420 + rcx & 4294967295
                                                                        rdx = rdx + rcx & 4294967295
                                                                        _v = rdx
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rcx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5699719
                                                                        rax = rax + 5699719 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5699780:
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5699785
                                                                            break
                                                                        f_3344 = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5699785:
                                                                        f_3344 = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                                else:
                                                    if rip < 5700630:
                                                        if rip == 5699865:
                                                            rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493756 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10109 else 0
                                                            rsi = 1 if _a ^ 2147483648 < 2147493757 else 0
                                                            rdx = rsi + (rsi << 2) & 4294967295
                                                            rcx = rcx + (rcx << 3) & 4294967295
                                                            r13 = rcx + (rdx << 1) + rax & 4294967295
                                                            rax = rax + rsi & 4294967295
                                                            _v = rax
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rax = _v & 18446744073709551615
                                                            rcx = 5699865
                                                            rax = rax + 5699865 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            if rip == 5700562:
                                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493690 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 10043 else 0
                                                                rcx = 1 if _a ^ 2147483648 < 2147493691 else 0
                                                                rdx = rcx - rax & 4294967295
                                                                rax = rdx + (rdx << 1) & 4294967295
                                                                rbx = r13 + (rax << 1) & 4294967295
                                                                r13 = r13 + rcx & 4294967295
                                                                _v = r13
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                rcx = 1345152
                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v & 18446744073709551615
                                                                rcx = 5700562
                                                                rax = rax + 5700562 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip == 5699926:
                                                                    r13 = r13 - 677 & 4294967295
                                                                    r8 = r8 & 4294967295 ^ 4260362135
                                                                    r9 = r9 & 4225756974
                                                                    rax = r9 + r8 + 34614588 & 4294967295
                                                                    rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                    rax = rax - rcx & 4294967295
                                                                    rcx = -(rax + rax & 23678) & 4294967295
                                                                    rax = rax + rcx + 1114975807 & 4294967295
                                                                    f_80 = f_80 & 18446744069414584320 | rax
                                                                    rax = rax ^ 1114975807
                                                                    rcx = 1096864
                                                                    rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                    rcx = rax << 2 & 4294967295 ^ 1897076788
                                                                    rdx = rcx + rcx & 514387400
                                                                    rax = (rax >> 30 | rcx) - rdx + 257193700 & 4294967295 ^ 257193701
                                                                    rcx = -(rax + rax & 2029150968) & 4294967295
                                                                    rax = rax + rcx + 1014575484 & 4294967295
                                                                    rcx = rax & 65535
                                                                    rdx = rax >> 16
                                                                    rax = f_872
                                                                    rdx = rdx ^ 48539
                                                                    rcx = rcx ^ 26735
                                                                    rsi = -(rcx + rcx & 112252) & 4294967295
                                                                    rcx = rcx + rsi + 1155259198 & 4294967295 ^ 2497436462
                                                                    rsi = -(rcx + rcx & 538408008) & 4294967295
                                                                    rcx = rcx + rsi - 1657030108 & 4294967295 ^ 1295730606
                                                                    rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rsi = 1548011021
                                                                    rdx = rdx ^ 1548011021
                                                                    rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rcx = rcx ^ 1548011021
                                                                    rsi = 1 if rdx < rcx else 0
                                                                    rsi = rsi | 1548011020
                                                                    r10 = r10 - 1743780722 & 4294967295
                                                                    _ma = rax + (r10 << 2) & 18446744073709551615
                                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                        vreg[(_ma - 1075838976) >> 2] = rsi
                                                                    else:
                                                                        wrmem(_ma, 4, rsi)
                                                                    rbx = r13
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714828
                                                                        break
                                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                                    rax = 0
                                                                    rdx = 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714856
                                                                        break
                                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                        break
                                                                    _a = rcx & 4294967295
                                                                    cf = 1 if _a < 1547979718 else 0
                                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                    rsi = rdx * 665 & 4294967295
                                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                                    rax = rbx + rdx + 660 & 4294967295
                                                                    _v = rax
                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                    rdx = 1345152
                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v & 18446744073709551615
                                                                    rdx = 5714828
                                                                    rax = rax + 5714828 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                else:
                                                                    if rip == 5700195:
                                                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493633 else 0
                                                                        _a = r11 & 4294967295
                                                                        cf = 1 if _a < 9986 else 0
                                                                        rsi = 1 if _a ^ 2147483648 < 2147493634 else 0
                                                                        r13 = rcx * 4294966264 - rsi + rax & 4294967295
                                                                        rax = rax + rsi & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5700195
                                                                        rax = rax + 5700195 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5700255:
                                                                        r13 = r13 - 1031 & 4294967295
                                                                        rax = 1 + r14 & 4294967295
                                                                        rcx = rax ^ 1274117597
                                                                        rax = (rcx + ((rax & 3421601245) << 1)) * 9427 + 1916939993 & 4294967295
                                                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                        rax = rax - rcx & 4294967295
                                                                        rcx = 1096864
                                                                        rdx = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                        rax = rdx >> 30
                                                                        rcx = rdx >> 27
                                                                        rsi = rcx & 6 ^ 2
                                                                        rdi = -(rsi + rsi & 4) & 4294967295
                                                                        rsi = rsi + rdi + 305092907 & 4294967295 ^ 2504747
                                                                        rdi = -(rsi + rsi & 538099784) & 4294967295
                                                                        rsi = rsi + rdi + 1356821733 & 4294967295
                                                                        rdx = rdx << 5 & 4294967295 ^ 2291712416
                                                                        rdi = -(rdx + rdx & 1459998848) & 4294967295
                                                                        rdx = rdx + rdi + 729999445 & 4294967295 ^ 729999444
                                                                        rsi = rsi ^ 1121326564 | rdx
                                                                        rcx = ~rcx & 4294967295
                                                                        rcx = (rcx << 31 | rsi >> 1) & 4294967295
                                                                        rdx = rcx << 30 & 4294967295
                                                                        rsi = rcx >> 2
                                                                        rcx = rcx >> 1 & 948538394
                                                                        rsi = rsi - rcx + 1548011021 & 4294967295 ^ 1548011021
                                                                        rdx = rdx | rsi
                                                                        rsi = rsi + rsi & 71304918
                                                                        rdx = rdx - rsi + 35652459 & 4294967295
                                                                        rax = rax ^ 1
                                                                        rdx = rdx ^ 35652459
                                                                        rax = rax | rdx
                                                                        rcx = rax & 2144847597
                                                                        rdx = rdx & 596836576 ^ rcx
                                                                        rdx = -(rdx + rdx) & 4294967295
                                                                        rax = (rax + rdx + 1548011021 & 4294967295) >> 16
                                                                        rcx = f_872
                                                                        rax = rax ^ 56742
                                                                        rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        rdi = rdi ^ 1548011021
                                                                        rax = alloc(rdi)
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5700547
                                                                            break
                                                                        f_3368 = rax
                                                                        rbx = r13
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5700547:
                                                                        f_3368 = rax
                                                                        rbx = r13
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                                    else:
                                                        if rip == 5701847:
                                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493676 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10029 else 0
                                                            rcx = 1 if _a ^ 2147483648 < 2147493677 else 0
                                                            rax = rax + (rax << 1) & 4294967295
                                                            rax = rax + rax & 4294967295
                                                            r13 = rax + (rcx << 2) + rbx & 4294967295
                                                            rbx = rbx + rcx & 4294967295
                                                            _v = rbx
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            rcx = 1345152
                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v & 18446744073709551615
                                                            rcx = 5701847
                                                            rax = rax + 5701847 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            if rip == 5701261:
                                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493647 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 10000 else 0
                                                                rcx = 1 if _a ^ 2147483648 < 2147493648 else 0
                                                                rax = rax + (rax << 2) + (rcx << 1) & 4294967295
                                                                rbx = r13 - rax & 4294967295
                                                                r13 = r13 + rcx & 4294967295
                                                                _v = r13
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                rcx = 1345152
                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v & 18446744073709551615
                                                                rcx = 5701261
                                                                rax = rax + 5701261 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip == 5700630:
                                                                    rbx = rbx - 859 & 4294967295
                                                                    rax = f_872
                                                                    r10 = r10 - 1743780722 & 4294967295
                                                                    rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    r8 = r8 & 4294967295 ^ 2675956702
                                                                    r9 = r9 & 1056946108
                                                                    rdx = r9 + r8 + 1619020021 & 4294967295
                                                                    rsi = ((rdx * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                    rdx = rdx - rsi & 4294967295
                                                                    rsi = 1096864
                                                                    rdx = (_ro0_u[rdx] if rdx < _ro0_n else rdmem((1096864 + (rdx << 2)) & 0xffffffffffffffff, 4))
                                                                    rdx = rdx >> 14 & 65535 ^ 4681
                                                                    rsi = -(rdx + rdx & 26560) & 4294967295
                                                                    rdx = rdx + rsi + 340960 & 4294967295 ^ 78242
                                                                    rsi = -(rdx + rdx & 702934) & 4294967295
                                                                    rdx = rdx + rsi + 1060986091 & 4294967295 ^ 1060748305
                                                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rdx = f_3384
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5708609
                                                                        break
                                                                    rcx = rcx ^ 1548011021
                                                                    _ma = rdx + (rcx << 2) & 18446744073709551615
                                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                        vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                    else:
                                                                        wrmem(_ma, 4, (rax & 0xffffffff))
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714828
                                                                        break
                                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                                    rax = 0
                                                                    rdx = 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714856
                                                                        break
                                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                        break
                                                                    _a = rcx & 4294967295
                                                                    cf = 1 if _a < 1547979718 else 0
                                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                    rsi = rdx * 665 & 4294967295
                                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                                    rax = rbx + rdx + 660 & 4294967295
                                                                    _v = rax
                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                    rdx = 1345152
                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v & 18446744073709551615
                                                                    rdx = 5714828
                                                                    rax = rax + 5714828 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                else:
                                                                    if rip < 5701467:
                                                                        if rip < 5701238:
                                                                            if rip == 5701117:
                                                                                rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493732 else 0
                                                                                _a = r11 & 4294967295
                                                                                cf = 1 if _a < 10085 else 0
                                                                                rsi = 1 if _a ^ 2147483648 < 2147493733 else 0
                                                                                rdx = rsi + (rsi << 2) + rcx & 4294967295
                                                                                r13 = rax - rdx & 4294967295
                                                                                rax = rax + rsi & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                                rax = _v & 18446744073709551615
                                                                                rcx = 5701117
                                                                                rax = rax + 5701117 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5701175:
                                                                                rdi = f_3768
                                                                                rax = 0
                                                                                rcx = 0
                                                                                _t = rdi
                                                                                cf = 0
                                                                                rax = 1 if _t == 0 else 0
                                                                                rcx = 1 if _t != 0 else 0
                                                                                rax = rax + rcx & 4294967295
                                                                                rbx = rax * 4294966540 + r13 & 4294967295
                                                                                rcx = rcx + r13 & 4294967295
                                                                                _v = rcx
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rcx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rcx = 5701175
                                                                                rax = rax + 5701175 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            else:
                                                                                raise KeyError(rip)
                                                                        else:
                                                                            if rip == 5701238:
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5701243
                                                                                    break
                                                                                f_3768 = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5701243:
                                                                                f_3768 = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5701327:
                                                                                rbx = rbx - 987 & 4294967295
                                                                                rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                                rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                                                                rcx = rax * 9427 & 4294967295 ^ 2918972799
                                                                                rax = (rax * 18854 & 1542978302) + rcx + 1375994497 & 4294967295
                                                                                rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                                rax = rax - rcx & 4294967295
                                                                                rcx = 1096864
                                                                                rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                                rax = rax >> 14 & 65535
                                                                                rcx = rax ^ 1547974396
                                                                                f_212 = f_212 & 18446744069414584320 | rcx
                                                                                rcx = f_872
                                                                                rax = rax ^ 61681
                                                                                rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                                rdi = rdi ^ 1548011021
                                                                                rax = alloc(rdi)
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5701467
                                                                                    break
                                                                                f_3416 = rax
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            else:
                                                                                raise KeyError(rip)
                                                                    else:
                                                                        if rip == 5701482:
                                                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493704 else 0
                                                                            _a = r11 & 4294967295
                                                                            cf = 1 if _a < 10057 else 0
                                                                            rcx = 1 if _a ^ 2147483648 < 2147493705 else 0
                                                                            rdx = rcx + (rcx << 1) & 4294967295
                                                                            rax = rdx + (rax << 2) & 4294967295
                                                                            rbx = r13 - rax & 4294967295
                                                                            r13 = r13 + rcx & 4294967295
                                                                            _v = r13
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rcx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rcx = 5701482
                                                                            rax = rax + 5701482 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            if rip == 5701467:
                                                                                f_3416 = rax
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5701548:
                                                                                rbx = rbx - 804 & 4294967295
                                                                                rax = 1 + r14 & 4294967295
                                                                                rcx = rax ^ 1856830455
                                                                                rax = (rcx + ((rax & 4004314103) << 1)) * 9427 + 1945999211 & 4294967295
                                                                                rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                                rax = rax - rcx & 4294967295
                                                                                rcx = -(rax + rax & 101402) & 4294967295
                                                                                rax = rax + rcx + 1548011021 & 4294967295 ^ 1548011021
                                                                                rcx = 1096864
                                                                                rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                                rcx = rax << 2 & 4294967295 ^ 1897076788
                                                                                rdx = -(rcx + rcx & 3096022040) & 4294967295
                                                                                rcx = rcx + rdx + 1548011021 & 4294967295
                                                                                rax = rax >> 30
                                                                                rcx = rcx ^ 1548011021 | rax
                                                                                rax = rcx ^ 1
                                                                                rdx = rax & 1070530503
                                                                                rcx = rcx & 50345474 ^ rdx
                                                                                rcx = -(rcx + rcx) & 4294967295
                                                                                rax = rax + rcx + 1020185029 & 4294967295
                                                                                rcx = rax ^ 3274782266
                                                                                rdx = -(rcx + rcx + 2 & 1072915480) & 4294967295
                                                                                rcx = rcx + rdx + 536457741 & 4294967295 ^ rax
                                                                                rax = rax ^ 1121161907
                                                                                rdx = -(rax + rax + 63260948 & 1609724882) & 4294967295
                                                                                rax = rax + rdx - 1310990733 & 4294967295
                                                                                rcx = (rcx ^ rax ^ 214843936) - 2115853175 & 4294967295
                                                                                rax = rcx ^ 1876229983
                                                                                rcx = rcx & 4023713631
                                                                                rax = (rax + (rcx << 1) - 1876229983 & 4294967295) >> 16
                                                                                rcx = f_872
                                                                                rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                                rdi = rdi ^ 1548011021
                                                                                rax = alloc(rdi)
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5701833
                                                                                    break
                                                                                f_3672 = rax
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5701833:
                                                                                f_3672 = rax
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            else:
                                                                                raise KeyError(rip)
                                else:
                                    if rip < 5703046:
                                        if rip == 5702150:
                                            rdx = rdx - 699 & 4294967295
                                            rax = 1 + r14 & 4294967295
                                            rcx = rax ^ 3077308350
                                            rax = (rcx + ((rax & 929824702) << 1)) * 9427 - 1576698266 & 4294967295
                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                            rax = rax - rcx & 4294967295
                                            rcx = 1096864
                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                            rcx = rax << 2 & 4294967295 ^ 1897076788
                                            rsi = -(rcx + rcx & 52257536) & 4294967295
                                            rcx = rcx + rsi + 26128768 & 4294967295
                                            rax = rax >> 30
                                            rsi = rcx & 65535
                                            rdi = rcx >> 16
                                            rax = (rax | 5384) ^ rsi
                                            rsi = f_872
                                            rdi = rdi ^ 32876
                                            rcx = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rsi + (rax << 2)) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rsi + (rdi << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                            rsi = 1548011021
                                            rax = rax ^ 1548011021
                                            rcx = rcx & -256 | rcx & 255 ^ 13
                                            rax = rax << (rcx & 31) & 4294967295
                                            rcx = rax + rax & 3096022042
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5710812
                                                break
                                            rcx = -rcx & 4294967295
                                            rax = rax + rcx + 1548011021 & 4294967295
                                            r13 = rdx & 4294967295
                                            steps += 1
                                            rip = 5714666
                                        else:
                                            if rip == 5702983:
                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493654 else 0
                                                _a = r11 & 4294967295
                                                cf = 1 if _a < 10007 else 0
                                                rdx = 1 if _a ^ 2147483648 < 2147493655 else 0
                                                rax = rdx + (rax << 1) & 4294967295
                                                rcx = r13 - rax & 4294967295
                                                r13 = r13 + rdx & 4294967295
                                                _v = r13
                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                rdx = 1345152
                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                rax = _v & 18446744073709551615
                                                rdx = 5702983
                                                rax = rax + 5702983 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5702521:
                                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493697 else 0
                                                    _a = r11 & 4294967295
                                                    cf = 1 if _a < 10050 else 0
                                                    rcx = 1 if _a ^ 2147483648 < 2147493698 else 0
                                                    rdx = (rcx << 3) - rcx & 4294967295
                                                    r13 = rdx + (rax << 1) + rbx & 4294967295
                                                    rbx = rbx + rcx & 4294967295
                                                    _v = rbx
                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                    rcx = 1345152
                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v & 18446744073709551615
                                                    rcx = 5702521
                                                    rax = rax + 5702521 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5702682:
                                                        rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493668 else 0
                                                        _a = r11 & 4294967295
                                                        cf = 1 if _a < 10021 else 0
                                                        rcx = 1 if _a ^ 2147483648 < 2147493669 else 0
                                                        rbx = rcx * 4294966368 & 4294967295
                                                        rax = rax + (rax << 2) & 4294967295
                                                        rbx = rbx - rax + r13 & 4294967295
                                                        r13 = r13 + rcx & 4294967295
                                                        _v = r13
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        rcx = 1345152
                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v & 18446744073709551615
                                                        rcx = 5702682
                                                        rax = rax + 5702682 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5702590:
                                                            r13 = r13 - 1 & 4294967295
                                                            r8 = r8 & 4294967295 ^ 1072897662
                                                            r9 = r9 & 2145795324
                                                            rax = r9 + r8 - 1072888235 & 4294967295
                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            rax = rax - rcx & 4294967295
                                                            rcx = 1096864
                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                            rax = rax << 2 & 4294967295 ^ 1897076788
                                                            rcx = -(rax + rax & 2229951608) & 4294967295
                                                            rax = rax + rcx + 1114975807 & 4294967295
                                                            f_80 = f_80 & 18446744069414584320 | rax
                                                            steps += 1
                                                            rip = 5710991
                                                        else:
                                                            if rip == 5702313:
                                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493640 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 9993 else 0
                                                                rcx = 1 if _a ^ 2147483648 < 2147493641 else 0
                                                                rdx = rcx + (rcx << 1) & 4294967295
                                                                rax = rax + rax & 4294967295
                                                                rbx = rax + (rdx << 1) + r13 & 4294967295
                                                                r13 = r13 + rcx & 4294967295
                                                                _v = r13
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                rcx = 1345152
                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v & 18446744073709551615
                                                                rcx = 5702313
                                                                rax = rax + 5702313 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip == 5702380:
                                                                    rbx = rbx - 1012 & 4294967295
                                                                    r8 = r8 & 4294967295 ^ 2145328766
                                                                    r9 = (r9 & 4290657532) + r8 & 4294967295
                                                                    rax = r9 + r9 + 4328618 & 3096022042
                                                                    r9 = r9 - rax - 597308318 & 4294967295 ^ 1548011021
                                                                    rax = ((r9 * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                    r9 = r9 - rax & 4294967295
                                                                    rax = (_ro0_u[r9] if r9 < _ro0_n else rdmem((1096864 + (r9 << 2)) & 0xffffffffffffffff, 4))
                                                                    rcx = f_872
                                                                    r10 = r10 - 1743780722 & 4294967295
                                                                    rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rax = rax >> 14 & 65535 ^ 61681
                                                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rcx = f_3768
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5702505
                                                                        break
                                                                    rdx = rdx ^ 1548011021
                                                                    _ma = rcx + (rdx << 2) & 18446744073709551615
                                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                        vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                    else:
                                                                        wrmem(_ma, 4, (rax & 0xffffffff))
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714828
                                                                        break
                                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                                    rax = 0
                                                                    rdx = 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714856
                                                                        break
                                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                        break
                                                                    _a = rcx & 4294967295
                                                                    cf = 1 if _a < 1547979718 else 0
                                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                    rsi = rdx * 665 & 4294967295
                                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                                    rax = rbx + rdx + 660 & 4294967295
                                                                    _v = rax
                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                    rdx = 1345152
                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v & 18446744073709551615
                                                                    rdx = 5714828
                                                                    rax = rax + 5714828 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                else:
                                                                    if rip < 5702834:
                                                                        if rip == 5702505:
                                                                            rdx = rdx ^ 1548011021
                                                                            _ma = rcx + (rdx << 2) & 18446744073709551615
                                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                            else:
                                                                                wrmem(_ma, 4, (rax & 0xffffffff))
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5702752:
                                                                            rax = rdi & 65535
                                                                            rcx = 0
                                                                            rdx = 0
                                                                            _a = rax
                                                                            cf = 1 if _a < 10021 else 0
                                                                            rcx = 1 if _a != 10021 else 0
                                                                            rdx = 1 if _a == 10021 else 0
                                                                            rcx = rcx + rdx & 4294967295
                                                                            r15 = rcx * 4294966373 + rbx & 4294967295
                                                                            rbx = rbx + rdx & 4294967295
                                                                            _v = rbx
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rcx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rcx = 5702752
                                                                            rax = rax + 5702752 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5702812:
                                                                            cf = 1 if f_3712 & 4294967295 < 1 else 0
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714663
                                                                                break
                                                                            r13 = r15
                                                                            steps += 1
                                                                            rip = 5714666
                                                                        else:
                                                                            raise KeyError(rip)
                                                                    else:
                                                                        if rip == 5702834:
                                                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493739 else 0
                                                                            _a = r11 & 4294967295
                                                                            cf = 1 if _a < 10092 else 0
                                                                            rcx = 1 if _a ^ 2147483648 < 2147493740 else 0
                                                                            rdx = rcx << 2
                                                                            rax = rax + rax - rdx + rbx & 4294967295
                                                                            rcx = rcx + rbx & 4294967295
                                                                            _v = rcx
                                                                            rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rcx] if rcx < _ro1_n else ((_tmp := rdmem((1345152 + (rcx << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rcx = _v & 18446744073709551615
                                                                            rdx = 5702834
                                                                            rcx = rcx + 5702834 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rcx
                                                                        else:
                                                                            if rip == 5702901:
                                                                                rdi = f_3672
                                                                                rcx = 0
                                                                                rdx = 0
                                                                                _t = rdi
                                                                                cf = 0
                                                                                rcx = 1 if _t == 0 else 0
                                                                                rdx = 1 if _t != 0 else 0
                                                                                rcx = rcx + rdx & 4294967295
                                                                                rbx = rcx * 4294966570 + rax & 4294967295
                                                                                rdx = rdx + rax & 4294967295
                                                                                _v = rdx
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rcx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rcx = 5702901
                                                                                rax = rax + 5702901 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5702961:
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5702966
                                                                                    break
                                                                                f_3672 = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5702966:
                                                                                f_3672 = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            else:
                                                                                raise KeyError(rip)
                                    else:
                                        if rip == 5704856:
                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493680 else 0
                                            _a = r11 & 4294967295
                                            cf = 1 if _a < 10033 else 0
                                            rdx = 1 if _a ^ 2147483648 < 2147493681 else 0
                                            r13 = rdx + rdx & 4294967295
                                            rax = rax + (rax << 1) & 4294967295
                                            r13 = r13 - rax + rcx & 4294967295
                                            rdx = rdx + rcx & 4294967295
                                            _v = rdx
                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                            rax = _v & 18446744073709551615
                                            rcx = 5704856
                                            rax = rax + 5704856 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip < 5703627:
                                                if rip == 5703209:
                                                    rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493717 else 0
                                                    _a = r11 & 4294967295
                                                    cf = 1 if _a < 10070 else 0
                                                    rcx = 1 if _a ^ 2147483648 < 2147493718 else 0
                                                    rdx = (rcx << 3) - rcx & 4294967295
                                                    r13 = rax * 4294966514 + rdx + rbx & 4294967295
                                                    rbx = rbx + rcx & 4294967295
                                                    _v = rbx
                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                    rcx = 1345152
                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v & 18446744073709551615
                                                    rcx = 5703209
                                                    rax = rax + 5703209 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5703283:
                                                        rax = rdi & 65535
                                                        rcx = 0
                                                        rdx = 0
                                                        _a = rax
                                                        cf = 1 if _a < 10063 else 0
                                                        rcx = 1 if _a != 10063 else 0
                                                        rdx = 1 if _a == 10063 else 0
                                                        rax = rdx << 2
                                                        r15 = rcx * 4294966507 - rax + r13 & 4294967295
                                                        rdx = rdx + r13 & 4294967295
                                                        _v = rdx
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        rcx = 1345152
                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v & 18446744073709551615
                                                        rcx = 5703283
                                                        rax = rax + 5703283 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    elif rip == 5703046:
                                                        rcx = rcx - 969 & 4294967295
                                                        r8 = r8 & 4294967295 ^ 1795158679
                                                        r9 = r9 & 3590317358
                                                        rax = r9 + r8 - 1795149252 & 4294967295
                                                        rdx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                        rax = rax - rdx & 4294967295
                                                        rdx = 1096864
                                                        rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                        rax = rax >> 14 & 65535 ^ 33570
                                                        rdx = -(rax + rax & 17726) & 4294967295
                                                        rax = rax + rdx + 682435231 & 4294967295 ^ 142676655
                                                        rdx = -(rax + rax & 1075056016) & 4294967295
                                                        rax = rax + rdx + 836372168 & 4294967295
                                                        rdx = rax ^ 1303544614
                                                        f_212 = f_212 & 18446744069414584320 | rdx
                                                        rdx = f_872
                                                        rax = rax ^ 301352235
                                                        rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                        rdx = f_3368
                                                        rax = rax ^ 1548011021
                                                        rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5711716
                                                            break
                                                        r13 = rcx & 4294967295
                                                        steps += 1
                                                        rip = 5714666
                                                    elif rip == 5703573:
                                                        rbx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493754 else 0
                                                        _a = r11 & 4294967295
                                                        cf = 1 if _a < 10107 else 0
                                                        rax = 1 if _a ^ 2147483648 < 2147493755 else 0
                                                        rdx = rax + (rax << 1) & 4294967295
                                                        rbx = rbx + rbx - rdx + rcx & 4294967295
                                                        rcx = rcx + rax & 4294967295
                                                        _v = rcx
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                        rax = _v & 18446744073709551615
                                                        rcx = 5703573
                                                        rax = rax + 5703573 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        raise KeyError(rip)
                                            else:
                                                if rip < 5704329:
                                                    if rip < 5704194:
                                                        if rip == 5704056:
                                                            rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493694 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10047 else 0
                                                            rdx = 1 if _a ^ 2147483648 < 2147493695 else 0
                                                            rsi = rdx + rdx & 4294967295
                                                            rcx = rcx + (rcx << 1) - rsi + rax & 4294967295
                                                            rdx = rdx + rax & 4294967295
                                                            _v = rdx
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rax = _v & 18446744073709551615
                                                            rdx = 5704056
                                                            rax = rax + 5704056 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            if rip == 5703627:
                                                                rbx = rbx - 670 & 4294967295
                                                                rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                rcx = r14 + rax + 1548011022 & 4294967295
                                                                rax = rcx ^ 1548011021
                                                                rdx = rax * 9427 & 4294967295 ^ 2130114551
                                                                rsi = rax * 18854 & 4260229102
                                                                rdx = rdx + rsi - 2130114551 & 4294967295
                                                                rsi = ((rdx * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                rdx = rdx - rsi & 4294967295
                                                                rsi = 1096864
                                                                rdx = (_ro0_u[rdx] if rdx < _ro0_n else rdmem((1096864 + (rdx << 2)) & 0xffffffffffffffff, 4))
                                                                rsi = 1548011021
                                                                rdx = rdx ^ 1548011021
                                                                rcx = (rcx ^ 2746956274) + rdx + 1 & 4294967295
                                                                rdx = rcx ^ 1583083261
                                                                rcx = rcx & 3730566909
                                                                rdx = rdx + rax + (rcx << 1) - 1583083261 & 4294967295
                                                                rsi = rdx ^ 4294900318
                                                                rdx = rdx & 4294900318
                                                                rax = f_872
                                                                r10 = r10 - 1743780722 & 4294967295
                                                                rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                f_212 = f_212 & 18446744069414584320 | rcx
                                                                rdx = rsi + (rdx << 1) + 66978 & 4294967295
                                                                rsi = rdx >> 14
                                                                rdx = rdx >> 13 & 872
                                                                rsi = rsi - rdx + 436 & 4294967295
                                                                rdx = rsi & 65535 ^ 26889
                                                                rsi = -(rdx + rdx & 16034) & 4294967295
                                                                rdx = rdx + rsi + 830807889 & 4294967295 ^ 145588057
                                                                rsi = -(rdx + rdx & 575064638) & 4294967295
                                                                rdx = rdx + rsi + 388195615 & 4294967295 ^ 772533320
                                                                rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                rdx = f_3696
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5708609
                                                                    break
                                                                rcx = rcx ^ 1548011021
                                                                _ma = rdx + (rcx << 2) & 18446744073709551615
                                                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                    vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                else:
                                                                    wrmem(_ma, 4, (rax & 0xffffffff))
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714828
                                                                    break
                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                rax = 0
                                                                rdx = 0
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714856
                                                                    break
                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                    break
                                                                _a = rcx & 4294967295
                                                                cf = 1 if _a < 1547979718 else 0
                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                rsi = rdx * 665 & 4294967295
                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                rax = rbx + rdx + 660 & 4294967295
                                                                _v = rax
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                rdx = 1345152
                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v & 18446744073709551615
                                                                rdx = 5714828
                                                                rax = rax + 5714828 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip < 5704039:
                                                                    if rip == 5703912:
                                                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493637 else 0
                                                                        _a = r11 & 4294967295
                                                                        cf = 1 if _a < 9990 else 0
                                                                        rsi = 1 if _a ^ 2147483648 < 2147493638 else 0
                                                                        rcx = rcx * 4294966282 & 4294967295
                                                                        r13 = rcx + (rsi << 3) + rax & 4294967295
                                                                        rax = rax + rsi & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5703912
                                                                        rax = rax + 5703912 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5703972:
                                                                        rdi = f_3448
                                                                        rax = 0
                                                                        rcx = 0
                                                                        _t = rdi
                                                                        cf = 0
                                                                        rax = 1 if _t == 0 else 0
                                                                        rcx = 1 if _t != 0 else 0
                                                                        rax = rax + rcx & 4294967295
                                                                        rbx = rax * 4294966274 + r13 & 4294967295
                                                                        rcx = rcx + r13 & 4294967295
                                                                        _v = rcx
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rcx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5703972
                                                                        rax = rax + 5703972 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5704034:
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5704039
                                                                            break
                                                                        f_3448 = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                                                else:
                                                                    if rip < 5704172:
                                                                        if rip == 5704039:
                                                                            f_3448 = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5704112:
                                                                            rdi = f_3664
                                                                            rax = 0
                                                                            rdx = 0
                                                                            _t = rdi
                                                                            cf = 0
                                                                            rax = 1 if _t == 0 else 0
                                                                            rdx = 1 if _t != 0 else 0
                                                                            rax = rax + rdx & 4294967295
                                                                            rbx = rax * 4294966458 + rcx & 4294967295
                                                                            rdx = rdx + rcx & 4294967295
                                                                            _v = rdx
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rcx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rcx = 5704112
                                                                            rax = rax + 5704112 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            raise KeyError(rip)
                                                                    else:
                                                                        if rip == 5704172:
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5704177
                                                                                break
                                                                            f_3664 = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5704177:
                                                                            f_3664 = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            raise KeyError(rip)
                                                    else:
                                                        if rip == 5704194:
                                                            rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493665 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10018 else 0
                                                            rdx = 1 if _a ^ 2147483648 < 2147493666 else 0
                                                            rsi = rdx * 4294966366 & 4294967295
                                                            r13 = rsi + (rcx << 1) + rax & 4294967295
                                                            rax = rax + rdx & 4294967295
                                                            _v = rax
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rax = _v & 18446744073709551615
                                                            rcx = 5704194
                                                            rax = rax + 5704194 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5704269:
                                                            rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493736 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10089 else 0
                                                            rdx = 1 if _a ^ 2147483648 < 2147493737 else 0
                                                            r13 = rdx + (rdx << 2) & 4294967295
                                                            rcx = rcx << 3 & 4294967295
                                                            r13 = r13 - rcx + rax & 4294967295
                                                            rax = rax + rdx & 4294967295
                                                            _v = rax
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rax = _v & 18446744073709551615
                                                            rcx = 5704269
                                                            rax = rax + 5704269 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5704253:
                                                            cf = 1 if f_3744 & 4294967295 < 1 else 0
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5713679
                                                                break
                                                            rax = 1548011021
                                                            rax = 1548011021 - cf & 4294967295
                                                            steps += 1
                                                            rip = 5714666
                                                        else:
                                                            raise KeyError(rip)
                                                else:
                                                    if rip < 5704588:
                                                        if rip == 5704329:
                                                            r13 = r13 - 748 & 4294967295
                                                            r8 = r8 & 4294967295 ^ 2013249532
                                                            r9 = (r9 & 4026499064) + r8 & 4294967295
                                                            rax = r9 + r9 + 268487086 & 3096022042
                                                            r9 = r9 - rax - 465229084 & 4294967295 ^ 1548011021
                                                            rax = ((r9 * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            r9 = r9 - rax & 4294967295
                                                            rax = 1096864
                                                            rcx = (_ro0_u[r9] if r9 < _ro0_n else rdmem((1096864 + (r9 << 2)) & 0xffffffffffffffff, 4))
                                                            rax = (rcx >> 21 & 1536 ^ 831847232) + 1469267746 & 4294967295
                                                            rcx = rcx << 2 & 4294967295 ^ 1897076788
                                                            rdx = -(rcx + rcx & 1240973464) & 4294967295
                                                            rcx = rcx + rdx + 620486734 & 4294967295
                                                            rax = (rax >> 9 | 2176843776) ^ 2502805
                                                            rdx = rax + rax & 8097248 ^ 4244635647
                                                            rax = (rax + rdx + 1874708209 & 4294967295 ^ rcx) >> 16
                                                            rcx = f_872
                                                            rax = rax ^ 19270
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rcx = f_3688
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5713827
                                                                break
                                                            rax = rax ^ 1548011021
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            steps += 1
                                                            rip = 5714666
                                                        elif rip == 5704531:
                                                            rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493651 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10004 else 0
                                                            rsi = 1 if _a ^ 2147483648 < 2147493652 else 0
                                                            rdx = rsi + (rsi << 2) & 4294967295
                                                            rcx = rdx + (rcx << 1) & 4294967295
                                                            rbx = rax - rcx & 4294967295
                                                            rax = rax + rsi & 4294967295
                                                            _v = rax
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rax = _v & 18446744073709551615
                                                            rcx = 5704531
                                                            rax = rax + 5704531 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            raise KeyError(rip)
                                                    else:
                                                        if rip == 5704776:
                                                            rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493708 else 0
                                                            _a = r11 & 4294967295
                                                            cf = 1 if _a < 10061 else 0
                                                            rdi = 1 if _a ^ 2147483648 < 2147493709 else 0
                                                            rdx = rdi * 4294966503 & 4294967295
                                                            r13 = rcx + (rcx << 2) + rdx + rax & 4294967295
                                                            rax = rax + rdi & 4294967295
                                                            _v = rax
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                            rax = _v & 18446744073709551615
                                                            rcx = 5704776
                                                            rax = rax + 5704776 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5704588:
                                                            rbx = rbx - 977 & 4294967295
                                                            r8 = r8 & 4294967295 ^ 1274965849
                                                            r9 = (r9 & 2549931698) + r8 & 4294967295
                                                            rax = r9 + r9 + 1745054452 & 3096022042
                                                            r9 = r9 - rax + 273054599 & 4294967295 ^ 1548011021
                                                            rax = ((r9 * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            r9 = r9 - rax & 4294967295
                                                            rax = 1096864
                                                            rdx = (_ro0_u[r9] if r9 < _ro0_n else rdmem((1096864 + (r9 << 2)) & 0xffffffffffffffff, 4))
                                                            rax = f_872
                                                            r10 = r10 - 1743780722 & 4294967295
                                                            rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            f_212 = f_212 & 18446744069414584320 | rcx
                                                            rdx = rdx >> 14 & 65535 ^ 31428
                                                            rsi = -(rdx + rdx & 30706) & 4294967295
                                                            rdx = rdx + rsi + 1237400569 & 4294967295 ^ 164115113
                                                            rsi = -(rdx + rdx & 2149602420) & 4294967295
                                                            rdx = rdx + rsi + 1393568314 & 4294967295 ^ 320448863
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rdx = f_3664
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5708609
                                                                break
                                                            rcx = rcx ^ 1548011021
                                                            _ma = rdx + (rcx << 2) & 18446744073709551615
                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                            else:
                                                                wrmem(_ma, 4, (rax & 0xffffffff))
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5714828
                                                                break
                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                            rax = 0
                                                            rdx = 0
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5714856
                                                                break
                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                break
                                                            _a = rcx & 4294967295
                                                            cf = 1 if _a < 1547979718 else 0
                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                            rsi = rdx * 665 & 4294967295
                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                            rax = rbx + rdx + 660 & 4294967295
                                                            _v = rax
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            rdx = 1345152
                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v & 18446744073709551615
                                                            rdx = 5714828
                                                            rax = rax + 5714828 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5704840:
                                                            cf = 1 if f_3672 & 4294967295 < 1 else 0
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5713679
                                                                break
                                                            rax = 1548011021
                                                            rax = 1548011021 - cf & 4294967295
                                                            steps += 1
                                                            rip = 5714666
                                                        else:
                                                            raise KeyError(rip)
                            else:
                                if rip == 5709032:
                                    r13 = r13 - 774 & 4294967295
                                    rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                    rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                    rcx = rax * 9427 & 4294967295 ^ 1019149272
                                    rax = (rax * 18854 & 2038298544) + rcx - 1019149272 & 4294967295
                                    rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                    rax = rax - rcx & 4294967295
                                    rcx = -(rax + rax & 101402) & 4294967295
                                    rax = rax + rcx + 1548011021 & 4294967295 ^ 1548011021
                                    rcx = 1096864
                                    rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                    rcx = rax << 2 & 4294967295 ^ 1897076788
                                    rdx = -(rcx + rcx & 3096022040) & 4294967295
                                    rcx = rcx + rdx + 1548011021 & 4294967295
                                    rax = rax >> 30
                                    rcx = rcx ^ 1548011021
                                    rax = (rax | rcx) ^ 1
                                    rdx = rax & 2097020607
                                    rcx = rcx & 268509712 ^ rdx
                                    rcx = -(rcx + rcx) & 4294967295
                                    rax = rax + rcx + 1828510895 & 4294967295
                                    rcx = rax & 65535
                                    rax = rax >> 16 ^ 60702
                                    rdx = f_872
                                    rcx = rcx ^ 11345
                                    rdi = -(rcx + rcx & 67956) & 4294967295
                                    rcx = rcx + rdi + 484934842 & 4294967295 ^ 161842319
                                    rdi = -(rcx + rcx & 680528030) & 4294967295
                                    rcx = rcx + rdi + 1447560271 & 4294967295
                                    rdi = rcx ^ 525243904
                                    rbx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                    rax = 1548011021
                                    rbx = rbx ^ 1548011021
                                    f_212 = f_212 & 18446744069414584320 | rdi
                                    rcx = rcx ^ 1124749325
                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                    f_212 = f_212 & 18446744069414584320 | rax
                                    rax = (rax ^ 1548011021) + rbx & 4294967295
                                    rcx = rax + rax & 4294967295
                                    steps += 1
                                    if steps >= max_steps:
                                        rip = 5709338
                                        break
                                    rcx = rcx & 3096022042
                                    rax = rax - rcx + 1548011021 & 4294967295
                                    steps += 1
                                    rip = 5714666
                                else:
                                    if rip == 5705686:
                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493644 else 0
                                        _a = r11 & 4294967295
                                        cf = 1 if _a < 9997 else 0
                                        rdx = 1 if _a ^ 2147483648 < 2147493645 else 0
                                        rsi = rdx + (rdx << 1) & 4294967295
                                        rdi = (rcx << 3) - rcx & 4294967295
                                        r13 = rdi + (rsi << 1) + rax & 4294967295
                                        rax = rax + rdx & 4294967295
                                        _v = rax
                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                        rax = _v & 18446744073709551615
                                        rcx = 5705686
                                        rax = rax + 5705686 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5711436:
                                            rcx = rcx - 968 & 4294967295
                                            rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                            rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                            rdx = rax * 9427 & 4294967295 ^ 3187629053
                                            rax = (rax * 18854 & 2080290810) + rdx + 1107338243 & 4294967295
                                            rdx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                            rax = rax - rdx & 4294967295
                                            rdi = 1096864
                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                            rax = rax >> 14 & 65535 ^ 41546
                                            rdx = -(rax + rax & 127948) & 4294967295
                                            rax = rax + rdx - 908199450 & 4294967295 ^ 1239247543
                                            rdx = -(rax + rax & 13266) & 4294967295
                                            rax = rax + rdx - 900720151 & 4294967295
                                            rdx = f_872
                                            rax = rax ^ 1246812163
                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                            rdx = rax ^ 1548011027
                                            rsi = rdx * 9427 & 4294967295 ^ 1047919167
                                            rdx = (rdx * 18854 & 2095838334) + rsi - 631387172 & 4294967295
                                            rsi = ((rdx * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                            rdx = rdx - rsi & 4294967295
                                            rsi = -(rdx + rdx & 101402) & 4294967295
                                            rdx = rdx + rsi + 1548011021 & 4294967295
                                            rax = rax ^ 1548011069
                                            rsi = -(rax + rax - 819459864 & 3096022042) & 4294967295
                                            rax = rax + rsi + 1138281089 & 4294967295
                                            rdx = rdx ^ 1548011021
                                            rax = (rax ^ (_ro0_u[rdx] if rdx < _ro0_n else rdmem((1096864 + (rdx << 2)) & 0xffffffffffffffff, 4)))
                                            rax = rax ^ 2361675812
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5711716
                                                break
                                            r13 = rcx & 4294967295
                                            steps += 1
                                            rip = 5714666
                                        else:
                                            if rip < 5709848:
                                                if rip < 5707502:
                                                    if rip < 5706402:
                                                        if rip == 5705752:
                                                            r13 = r13 - 999 & 4294967295
                                                            r8 = r8 & 4294967295 ^ 1060109759
                                                            r9 = r9 & 2120219518
                                                            rax = r9 + r8 - 1060100332 & 4294967295
                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            rax = rax - rcx & 4294967295
                                                            rcx = 1096864
                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                            rax = rax >> 14 & 65535 ^ 34614
                                                            rcx = -(rax + rax & 64462) & 4294967295
                                                            rax = rax + rcx + 1846312423 & 4294967295 ^ 1024241602
                                                            rcx = -(rax + rax & 570696632) & 4294967295
                                                            rax = rax + rcx + 962204124 & 4294967295
                                                            rcx = f_872
                                                            rax = rax ^ 1784329278
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rcx = f_3504
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5713827
                                                                break
                                                            rax = rax ^ 1548011021
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            steps += 1
                                                            rip = 5714666
                                                        else:
                                                            if rip == 5706340:
                                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493729 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 10082 else 0
                                                                rdx = 1 if _a ^ 2147483648 < 2147493730 else 0
                                                                rsi = rdx * 4294966531 & 4294967295
                                                                rax = rax + (rax << 2) & 4294967295
                                                                r13 = rsi + (rax << 1) + rcx & 4294967295
                                                                rcx = rcx + rdx & 4294967295
                                                                _v = rcx
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                rax = _v & 18446744073709551615
                                                                rcx = 5706340
                                                                rax = rax + 5706340 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip < 5706040:
                                                                    if rip < 5705891:
                                                                        if rip == 5705542:
                                                                            rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493750 else 0
                                                                            _a = r11 & 4294967295
                                                                            cf = 1 if _a < 10103 else 0
                                                                            rsi = 1 if _a ^ 2147483648 < 2147493751 else 0
                                                                            rdx = rsi + (rsi << 2) & 4294967295
                                                                            rdx = rdx + (rdx << 1) & 4294967295
                                                                            rdi = rcx + (rcx << 2) & 4294967295
                                                                            rcx = rcx + (rdi << 1) + rdx + rax & 4294967295
                                                                            rax = rax + rsi & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5705542
                                                                            rax = rax + 5705542 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            if rip == 5705605:
                                                                                rdi = f_3504
                                                                                rax = 0
                                                                                rdx = 0
                                                                                _t = rdi
                                                                                cf = 0
                                                                                rax = 1 if _t == 0 else 0
                                                                                rdx = 1 if _t != 0 else 0
                                                                                rax = rax + rdx & 4294967295
                                                                                rbx = rax * 4294966603 + rcx & 4294967295
                                                                                rdx = rdx + rcx & 4294967295
                                                                                _v = rdx
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rcx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rcx = 5705605
                                                                                rax = rax + 5705605 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5705664:
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5705669
                                                                                    break
                                                                                f_3504 = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5705669:
                                                                                f_3504 = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            else:
                                                                                raise KeyError(rip)
                                                                    else:
                                                                        if rip == 5705891:
                                                                            rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493701 else 0
                                                                            _a = r11 & 4294967295
                                                                            cf = 1 if _a < 10054 else 0
                                                                            rsi = 1 if _a ^ 2147483648 < 2147493702 else 0
                                                                            rdx = rsi << 4 & 4294967295
                                                                            r15 = rcx + (rcx << 3) + rdx + rax & 4294967295
                                                                            rax = rax + rsi & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                            rax = _v & 18446744073709551615
                                                                            rcx = 5705891
                                                                            rax = rax + 5705891 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            if rip == 5705954:
                                                                                rdi = f_3656
                                                                                rax = 0
                                                                                rcx = 0
                                                                                _t = rdi
                                                                                cf = 0
                                                                                rax = 1 if _t == 0 else 0
                                                                                rcx = 1 if _t != 0 else 0
                                                                                rax = rax + rcx & 4294967295
                                                                                rbx = rax * 4294966471 + r15 & 4294967295
                                                                                rcx = rcx + r15 & 4294967295
                                                                                _v = rcx
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rcx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rcx = 5705954
                                                                                rax = rax + 5705954 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5706016:
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5706021
                                                                                    break
                                                                                f_3656 = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5706021:
                                                                                f_3656 = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            else:
                                                                                raise KeyError(rip)
                                                                else:
                                                                    if rip < 5706179:
                                                                        if rip == 5706040:
                                                                            rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493673 else 0
                                                                            _a = r11 & 4294967295
                                                                            cf = 1 if _a < 10026 else 0
                                                                            rcx = 1 if _a ^ 2147483648 < 2147493674 else 0
                                                                            r13 = rcx * 4294966388 & 4294967295
                                                                            rax = rax + rax & 4294967295
                                                                            r13 = r13 - rax + rdi & 4294967295
                                                                            rdi = rdi + rcx & 4294967295
                                                                            _v = rdi
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                            rax = _v & 18446744073709551615
                                                                            rcx = 5706040
                                                                            rax = rax + 5706040 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5706117:
                                                                            rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493743 else 0
                                                                            _a = r11 & 4294967295
                                                                            cf = 1 if _a < 10096 else 0
                                                                            rdx = 1 if _a ^ 2147483648 < 2147493744 else 0
                                                                            rsi = rdx + (rdx << 2) & 4294967295
                                                                            rcx = rcx * 4294966586 & 4294967295
                                                                            r13 = rcx + (rsi << 1) + rax & 4294967295
                                                                            rax = rax + rdx & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                            rax = _v & 18446744073709551615
                                                                            rcx = 5706117
                                                                            rax = rax + 5706117 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5706102:
                                                                            cf = 1 if f_3560 & 4294967295 < 1 else 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5713679
                                                                                break
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5714666
                                                                        else:
                                                                            raise KeyError(rip)
                                                                    else:
                                                                        if rip < 5706245:
                                                                            if rip == 5706179:
                                                                                rdi = f_3696
                                                                                rax = 0
                                                                                rcx = 0
                                                                                _t = rdi
                                                                                cf = 0
                                                                                rax = 1 if _t == 0 else 0
                                                                                rcx = 1 if _t != 0 else 0
                                                                                rax = rax + rcx & 4294967295
                                                                                rbx = rax * 4294966576 + r13 & 4294967295
                                                                                rcx = rcx + r13 & 4294967295
                                                                                _v = rcx
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rcx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rcx = 5706179
                                                                                rax = rax + 5706179 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5706240:
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5706245
                                                                                    break
                                                                                f_3696 = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            else:
                                                                                raise KeyError(rip)
                                                                        else:
                                                                            if rip == 5706245:
                                                                                f_3696 = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5706263:
                                                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493658 else 0
                                                                                _a = r11 & 4294967295
                                                                                cf = 1 if _a < 10011 else 0
                                                                                rcx = 1 if _a ^ 2147483648 < 2147493659 else 0
                                                                                r13 = rcx * 4294966344 & 4294967295
                                                                                rax = rax + (rax << 2) & 4294967295
                                                                                r13 = r13 - rax + rdi & 4294967295
                                                                                rdi = rdi + rcx & 4294967295
                                                                                _v = rdi
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                                rax = _v & 18446744073709551615
                                                                                rcx = 5706263
                                                                                rax = rax + 5706263 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5706327:
                                                                                cf = 1 if f_3384 & 4294967295 < 1 else 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5713679
                                                                                    break
                                                                                rax = 1548011021
                                                                                rax = 1548011021 - cf & 4294967295
                                                                                steps += 1
                                                                                rip = 5714666
                                                                            else:
                                                                                raise KeyError(rip)
                                                    else:
                                                        if rip == 5707182:
                                                            r13 = r13 - 1021 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                            rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                                            rcx = rax * 9427 & 4294967295 ^ 4294766578
                                                            rax = (rax * 18854 & 4294565860) + rcx + 200718 & 4294967295
                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            rax = rax - rcx & 4294967295
                                                            rcx = -(rax + rax & 90880) & 4294967295
                                                            rax = rax + rcx + 26128768 & 4294967295 ^ 26128768
                                                            rcx = 1096864
                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                            rcx = rax << 2 & 4294967295 ^ 1897076788
                                                            rdx = -(rcx + rcx & 3096022040) & 4294967295
                                                            rcx = rcx + rdx + 1548011021 & 4294967295
                                                            rax = rax >> 30
                                                            rcx = rcx ^ 1548011021
                                                            rax = (rax | rcx) ^ 1
                                                            rdx = rax & 2009002943
                                                            rcx = rcx & 287572540 ^ rdx
                                                            rcx = -(rcx + rcx) & 4294967295
                                                            rax = (rax + rcx + 1721430403 & 4294967295) >> 16
                                                            rcx = rax ^ 1547968885
                                                            f_212 = f_212 & 18446744069414584320 | rcx
                                                            rcx = f_872
                                                            rax = rax ^ 59256
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rcx = f_3664
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5713827
                                                                break
                                                            rax = rax ^ 1548011021
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            steps += 1
                                                            rip = 5714666
                                                        else:
                                                            if rip == 5706418:
                                                                rax = 1 if r11 & 4294967295 ^ 2147483648 > 2147493687 else 0
                                                                _a = r11 & 4294967295
                                                                cf = 1 if _a < 10040 else 0
                                                                rcx = 1 if _a ^ 2147483648 < 2147493688 else 0
                                                                rdx = rcx + (rcx << 2) & 4294967295
                                                                rbx = rdx + (rax << 2) + rdi & 4294967295
                                                                rdi = rdi + rcx & 4294967295
                                                                _v = rdi
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                rax = _v & 18446744073709551615
                                                                rcx = 5706418
                                                                rax = rax + 5706418 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip < 5706816:
                                                                    if rip == 5706622:
                                                                        rcx = 1 if r11 & 4294967295 ^ 2147483648 > 2147493758 else 0
                                                                        _a = r11 & 4294967295
                                                                        cf = 1 if _a < 10111 else 0
                                                                        rdx = 1 if _a ^ 2147483648 < 2147493759 else 0
                                                                        rsi = rdx + (rdx << 2) & 4294967295
                                                                        rcx = rcx + (rcx << 1) & 4294967295
                                                                        rcx = rcx + rcx & 4294967295
                                                                        rbx = rcx + (rsi << 2) + rax & 4294967295
                                                                        rax = rax + rdx & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        _v = (_ro1_i[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r12 + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_i[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp)))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5706622
                                                                        rax = rax + 5706622 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        if rip == 5706402:
                                                                            cf = 1 if f_3568 & 4294967295 < 1 else 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5713679
                                                                                break
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5714666
                                                                        elif rip == 5706681:
                                                                            rbx = rbx - 669 & 4294967295
                                                                            r8 = r8 & 4294967295 ^ 3482775405
                                                                            r9 = r9 & 2670583514
                                                                            rax = r9 + r8 + 812201318 & 4294967295
                                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                            rax = rax - rcx & 4294967295
                                                                            rcx = 1096864
                                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                            rax = rax >> 14 & 65535 ^ 28947
                                                                            rcx = -(rax + rax & 114984) & 4294967295
                                                                            rax = rax + rcx + 302440596 & 4294967295 ^ 302408054
                                                                            rcx = f_872
                                                                            rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                            f_212 = f_212 & 18446744069414584320 | rdi
                                                                            rdi = rdi ^ 1548011021
                                                                            rax = alloc(rdi)
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5706801
                                                                                break
                                                                            f_3696 = rax
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5706801:
                                                                            f_3696 = rax
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            raise KeyError(rip)
                                                                else:
                                                                    if rip < 5707417:
                                                                        if rip == 5706816:
                                                                            rbx = rbx - 879 & 4294967295
                                                                            r8 = r8 & 4294967295 ^ 4277888756
                                                                            r9 = (r9 & 4260810216) + r8 & 4294967295
                                                                            rax = r9 + r9 + 34175934 & 3096022042
                                                                            r9 = r9 - rax + 1565098988 & 4294967295 ^ 1548011021
                                                                            rax = ((r9 * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                            r9 = r9 - rax & 4294967295
                                                                            rax = r9 + r9 & 101402
                                                                            r9 = r9 - rax + 1548011021 & 4294967295 ^ 1548011021
                                                                            rax = (_ro0_u[r9] if r9 < _ro0_n else rdmem((1096864 + (r9 << 2)) & 0xffffffffffffffff, 4))
                                                                            rax = rax >> 14 & 65535
                                                                            rcx = rax ^ 1547974396
                                                                            f_212 = f_212 & 18446744069414584320 | rcx
                                                                            rcx = f_872
                                                                            rax = rax ^ 61681
                                                                            rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                            rdi = rdi ^ 1548011021
                                                                            rax = alloc(rdi)
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5706975
                                                                                break
                                                                            f_3448 = rax
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5706975:
                                                                            f_3448 = rax
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            raise KeyError(rip)
                                                                    else:
                                                                        if rip == 5707417:
                                                                            rdi = f_3560
                                                                            rax = 0
                                                                            rcx = 0
                                                                            _t = rdi
                                                                            cf = 0
                                                                            rax = 1 if _t == 0 else 0
                                                                            rcx = 1 if _t != 0 else 0
                                                                            rax = rax + rcx & 4294967295
                                                                            rbx = rax * 4294966445 + r15 & 4294967295
                                                                            rcx = rcx + r15 & 4294967295
                                                                            _v = rcx
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rcx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rcx = 5707417
                                                                            rax = rax + 5707417 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5707478:
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5707483
                                                                                break
                                                                            f_3560 = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5707483:
                                                                            f_3560 = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            raise KeyError(rip)
                                                else:
                                                    if rip == 5709358:
                                                        rcx = rcx - 865 & 4294967295
                                                        r8 = r8 & 4294967295 ^ 4026269157
                                                        r9 = r9 & 3757571018
                                                        rax = r9 + r8 + 268707566 & 4294967295
                                                        rdx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                        rax = rax - rdx & 4294967295
                                                        rdx = 1096864
                                                        rsi = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                        rax = f_872
                                                        r10 = r10 - 1743780722 & 4294967295
                                                        rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                        rsi = rsi >> 14 & 65535 ^ 42763
                                                        rdi = -(rsi + rsi & 17632) & 4294967295
                                                        rsi = rsi + rdi + 19145328 & 4294967295 ^ 2634336
                                                        rdi = -(rsi + rsi & 954226) & 4294967295
                                                        rsi = rsi + rdi + 1311197113 & 4294967295 ^ 1328218195
                                                        rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rsi << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                        rsi = f_3568
                                                        rdx = rdx ^ 1548011021
                                                        _ma = rsi + (rdx << 2) & 18446744073709551615
                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                            vreg[(_ma - 1075838976) >> 2] = rax
                                                        else:
                                                            wrmem(_ma, 4, rax)
                                                        rbx = rcx
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5714828
                                                            break
                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                        rax = 0
                                                        rdx = 0
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5714856
                                                            break
                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                            break
                                                        _a = rcx & 4294967295
                                                        cf = 1 if _a < 1547979718 else 0
                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                        rsi = rdx * 665 & 4294967295
                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                        rax = rbx + rdx + 660 & 4294967295
                                                        _v = rax
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        rdx = 1345152
                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v & 18446744073709551615
                                                        rdx = 5714828
                                                        rax = rax + 5714828 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5707502:
                                                            r8 = r8 & 4294967295 ^ 2137980206
                                                            r9 = r9 & 4275960412
                                                            rax = r9 + r8 - 2137970779 & 4294967295
                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            rax = rax - rcx & 4294967295
                                                            rcx = 1096864
                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                            rcx = rax << 2 & 4294967295 ^ 1897076788
                                                            rdx = rcx + rcx & 2134006640
                                                            rcx = rcx - rdx & 4294967295
                                                            rax = (rax >> 30) + rcx + 1067003320 & 4294967295 ^ 1067003321
                                                            rcx = -(rax + rax & 3729789104) + rax & 4294967295
                                                            rcx = rcx + 1864894552 & 4294967295
                                                            r8 = f_872
                                                            r10 = r10 - 1743780722 & 4294967295
                                                            r10 = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r8 + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            r9 = f_3456
                                                            r10 = r10 ^ 1548011021
                                                            rdi = r9 + r10 & 18446744073709551615
                                                            rdx = rdi & 4294967295
                                                            rsi = rdi << 5 & 4294967295
                                                            rdx = rdx - rsi & 4294967295
                                                            rcx = rcx >> 16 ^ 61130
                                                            rdx = ((rdx & -0x100) | ((rdx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((r8 + (rcx << 2)) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                            rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := 7412368) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rsi = rdmem(7409768, 8)
                                                            rcx = rcx & 254629208
                                                            rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rsi + rcx) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rsi = rcx + rdi + 254629210 & 4294967295
                                                            rcx = rcx + rdi + 254629212 & 4294967295
                                                            rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := 7409832) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rax = 2453762273
                                                            rdi = rdi ^ 2453762273
                                                            rsi = rsi & rdi
                                                            rcx = rcx & rdi
                                                            rdi = rdmem(7412376, 8)
                                                            rax = 8101686539900007000
                                                            rdi = rdi ^ 8101686539900007000
                                                            rdx = ((rdx & -0x100) | ((rdx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rdi + rsi) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                            rdx = ((rdx & -0x100) | ((rdx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rdi + rcx) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                            rdx = rdx & -256 | rdx & 255 ^ 182
                                                            wrmem(((r9 + r10) & 0xffffffffffffffff), 1, (rdx & 0xff))
                                                            rbx = rbx - 933 & 4294967295
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5714828
                                                                break
                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                            rax = 0
                                                            rdx = 0
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5714856
                                                                break
                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                break
                                                            _a = rcx & 4294967295
                                                            cf = 1 if _a < 1547979718 else 0
                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                            rsi = rdx * 665 & 4294967295
                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                            rax = rbx + rdx + 660 & 4294967295
                                                            _v = rax
                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                            rdx = 1345152
                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v & 18446744073709551615
                                                            rdx = 5714828
                                                            rax = rax + 5714828 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            if rip == 5708455:
                                                                rbx = rbx - 827 & 4294967295
                                                                r8 = r8 & 4294967295 ^ 3471565011
                                                                r9 = r9 & 2648162726
                                                                rax = r9 + r8 + 823411712 & 4294967295
                                                                rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                rax = rax - rcx & 4294967295
                                                                rcx = 1096864
                                                                rdx = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                rax = f_872
                                                                r10 = r10 - 1743780722 & 4294967295
                                                                rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                f_212 = f_212 & 18446744069414584320 | rcx
                                                                rdx = rdx >> 14 & 65535 ^ 17076
                                                                rsi = -(rdx + rdx & 16070) & 4294967295
                                                                rdx = rdx + rsi + 278929251 & 4294967295 ^ 56631011
                                                                rsi = -(rdx + rdx & 559813072) & 4294967295
                                                                rdx = rdx + rsi + 1420757224 & 4294967295 ^ 1198504749
                                                                rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                rdx = f_3520
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5708609
                                                                    break
                                                                rcx = rcx ^ 1548011021
                                                                _ma = rdx + (rcx << 2) & 18446744073709551615
                                                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                    vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                else:
                                                                    wrmem(_ma, 4, (rax & 0xffffffff))
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714828
                                                                    break
                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                rax = 0
                                                                rdx = 0
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714856
                                                                    break
                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                    break
                                                                _a = rcx & 4294967295
                                                                cf = 1 if _a < 1547979718 else 0
                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                rsi = rdx * 665 & 4294967295
                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                rax = rbx + rdx + 660 & 4294967295
                                                                _v = rax
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                rdx = 1345152
                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v & 18446744073709551615
                                                                rdx = 5714828
                                                                rax = rax + 5714828 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip == 5709525:
                                                                    r13 = r13 - 676 & 4294967295
                                                                    r8 = r8 & 4294967295 ^ 2101231357
                                                                    r9 = (r9 & 4202462714) + r8 & 4294967295
                                                                    rax = r9 + r9 + 92523436 & 3096022042
                                                                    r9 = r9 - rax - 553210909 & 4294967295 ^ 1548011021
                                                                    rax = ((r9 * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                    r9 = r9 - rax & 4294967295
                                                                    rax = (_ro0_u[r9] if r9 < _ro0_n else rdmem((1096864 + (r9 << 2)) & 0xffffffffffffffff, 4))
                                                                    rax = rax >> 14 & 65535 ^ 61681
                                                                    rcx = f_872
                                                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rcx = f_3672
                                                                    rax = rax ^ 1548011021
                                                                    rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + rax) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                                                    rax = rax ^ 84
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5709653
                                                                        break
                                                                    rcx = rax + rax & 26
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5709659
                                                                        break
                                                                    rcx = -rcx & 4294967295
                                                                    rax = rax + rcx + 1548011021 & 4294967295
                                                                    steps += 1
                                                                    rip = 5714666
                                                                else:
                                                                    if rip == 5709692:
                                                                        r8 = r8 & 4294967295 ^ 3470515703
                                                                        r9 = r9 & 2646064110
                                                                        rax = r9 + r8 + 824461020 & 4294967295
                                                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                        rax = rax - rcx & 4294967295
                                                                        rcx = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                        r8 = f_872
                                                                        r10 = r10 - 1743780722 & 4294967295
                                                                        r10 = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r8 + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        rcx = rcx >> 14 & 65535 ^ 21654
                                                                        rsi = -(rcx + rcx & 19198) & 4294967295
                                                                        rcx = rcx + rsi + 574760319 & 4294967295 ^ 38609147
                                                                        rsi = -(rcx + rcx & 1075729888) & 4294967295
                                                                        rcx = rcx + rsi + 861874928 & 4294967295 ^ 324045587
                                                                        r9 = f_3824
                                                                        r10 = r10 ^ 1548011021
                                                                        rdi = r9 + (r10 << 2) & 18446744073709551615
                                                                        rdx = rdi * 1991943767 & 4294967295
                                                                        steps += 1
                                                                        rip = 5709848
                                                                    else:
                                                                        if rip == 5707968:
                                                                            r13 = r13 - 806 & 4294967295
                                                                            r8 = r8 & 4294967295 ^ 4093602773
                                                                            r9 = (r9 & 3892238250) + r8 & 4294967295
                                                                            rax = r9 + r9 + 402747900 & 3096022042
                                                                            r9 = r9 - rax + 1749384971 & 4294967295 ^ 1548011021
                                                                            rax = ((r9 * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                            r9 = r9 - rax & 4294967295
                                                                            rax = (_ro0_u[r9] if r9 < _ro0_n else rdmem((1096864 + (r9 << 2)) & 0xffffffffffffffff, 4))
                                                                            rcx = f_872
                                                                            r10 = r10 - 1743780722 & 4294967295
                                                                            rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                            rax = rax >> 14 & 65535 ^ 28947
                                                                            rsi = -(rax + rax & 37772) & 4294967295
                                                                            rax = rax + rsi + 321931718 & 4294967295 ^ 321964068
                                                                            rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                                                            rdx = rdx ^ 1548011021
                                                                            rax = rax & -256 | rax & 255 ^ 13
                                                                            rcx = f_408
                                                                            wrmem(((rcx + rdx) & 0xffffffffffffffff), 1, (rax & 0xff))
                                                                            rbx = r13
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            if rip < 5708685:
                                                                                if rip < 5708397:
                                                                                    if rip == 5708139:
                                                                                        rbx = rbx - 893 & 4294967295
                                                                                        r8 = r8 & 4294967295 ^ 4084954863
                                                                                        r9 = r9 & 3874942430
                                                                                        rax = r9 + r8 + 210021860 & 4294967295
                                                                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                                        rax = rax - rcx & 4294967295
                                                                                        rcx = 1096864
                                                                                        rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                                        rax = rax >> 14 & 65535 ^ 9856
                                                                                        rcx = -(rax + rax & 101442) & 4294967295
                                                                                        rax = rax + rcx - 1834301919 & 4294967295 ^ 35903137
                                                                                        rcx = -(rax + rax & 17081996) & 4294967295
                                                                                        rax = rax + rcx - 2068425914 & 4294967295
                                                                                        rcx = rax ^ 1216041914
                                                                                        f_212 = f_212 & 18446744069414584320 | rcx
                                                                                        rcx = f_872
                                                                                        rax = rax ^ 339711415
                                                                                        r11 = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                                        r8 = f_3824
                                                                                        r11 = r11 ^ 1548011021
                                                                                        r9 = r8 + (r11 << 2) & 18446744073709551615
                                                                                        rsi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := 7412368) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                                        rdi = rdmem(7409768, 8)
                                                                                        rsi = rsi & 578459292
                                                                                        rsi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdi + rsi) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                                        rdi = rsi + r9 + 578459294 & 4294967295
                                                                                        rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := 7409832) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                                        rax = 2453762273
                                                                                        rcx = rcx ^ 2453762273
                                                                                        rdi = rdi & rcx
                                                                                        rdx = rdmem(7412376, 8)
                                                                                        rax = 8101686539900007000
                                                                                        rdx = rdx ^ 8101686539900007000
                                                                                        rsi = rsi + r9 + 578459296 & 4294967295
                                                                                        rax = r9 * 1991943767 & 4294967295
                                                                                        rax = (rax ^ (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r8 + (r11 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))))
                                                                                        rax = (rax ^ (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + rdi) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))))
                                                                                        rsi = rsi & rcx
                                                                                        rax = (rax ^ (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + rsi) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))))
                                                                                        rax = rax ^ 1421881545
                                                                                        steps += 1
                                                                                        if steps >= max_steps:
                                                                                            rip = 5708397
                                                                                            break
                                                                                        rcx = -(rax + rax & 3096022042) & 4294967295
                                                                                        rax = rax + rcx + 1548011021 & 4294967295
                                                                                        r13 = rbx & 4294967295
                                                                                        steps += 1
                                                                                        rip = 5714666
                                                                                    else:
                                                                                        if rip == 5707773:
                                                                                            r15 = r15 - 745 & 4294967295
                                                                                            r8 = r8 & 4294967295 ^ 2868359035
                                                                                            r9 = r9 & 1441750774
                                                                                            rax = r9 + r8 + 1426617688 & 4294967295
                                                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                                            rax = rax - rcx & 4294967295
                                                                                            rcx = -(rax + rax & 101402) & 4294967295
                                                                                            rax = rax + rcx + 1548011021 & 4294967295 ^ 1548011021
                                                                                            rcx = 1096864
                                                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                                            rax = rax >> 14 & 65535 ^ 53492
                                                                                            rcx = -(rax + rax & 18728) & 4294967295
                                                                                            rax = rax + rcx + 1268196500 & 4294967295 ^ 22488535
                                                                                            rcx = -(rax + rax & 95270268) & 4294967295
                                                                                            rax = rax + rcx + 316070590 & 4294967295 ^ 1477901304
                                                                                            rcx = f_872
                                                                                            rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                                            rdi = rdi ^ 1548011021
                                                                                            rax = alloc(rdi)
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5707934
                                                                                                break
                                                                                            f_3560 = rax
                                                                                            rbx = r15
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714828
                                                                                                break
                                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                                            rax = 0
                                                                                            rdx = 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714856
                                                                                                break
                                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                                break
                                                                                            _a = rcx & 4294967295
                                                                                            cf = 1 if _a < 1547979718 else 0
                                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                            rsi = rdx * 665 & 4294967295
                                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                                            _v = rax
                                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                            rdx = 1345152
                                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                            rax = _v & 18446744073709551615
                                                                                            rdx = 5714828
                                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                                            steps += 1
                                                                                            rip = rax
                                                                                        elif rip == 5707934:
                                                                                            f_3560 = rax
                                                                                            rbx = r15
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714828
                                                                                                break
                                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                                            rax = 0
                                                                                            rdx = 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714856
                                                                                                break
                                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                                break
                                                                                            _a = rcx & 4294967295
                                                                                            cf = 1 if _a < 1547979718 else 0
                                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                            rsi = rdx * 665 & 4294967295
                                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                                            _v = rax
                                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                            rdx = 1345152
                                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                            rax = _v & 18446744073709551615
                                                                                            rdx = 5714828
                                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                                            steps += 1
                                                                                            rip = rax
                                                                                        elif rip == 5707952:
                                                                                            cf = 1 if f_3368 & 4294967295 < 1 else 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5713679
                                                                                                break
                                                                                            rax = 1548011021
                                                                                            rax = 1548011021 - cf & 4294967295
                                                                                            steps += 1
                                                                                            rip = 5714666
                                                                                        else:
                                                                                            raise KeyError(rip)
                                                                                else:
                                                                                    if rip < 5708440:
                                                                                        if rip == 5708397:
                                                                                            rcx = -(rax + rax & 3096022042) & 4294967295
                                                                                            rax = rax + rcx + 1548011021 & 4294967295
                                                                                            r13 = rbx & 4294967295
                                                                                            steps += 1
                                                                                            rip = 5714666
                                                                                        elif rip == 5708424:
                                                                                            cf = 1 if f_3520 & 4294967295 < 1 else 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5713679
                                                                                                break
                                                                                            rax = 1548011021
                                                                                            rax = 1548011021 - cf & 4294967295
                                                                                            steps += 1
                                                                                            rip = 5714666
                                                                                        else:
                                                                                            raise KeyError(rip)
                                                                                    else:
                                                                                        if rip == 5708440:
                                                                                            cf = 1 if f_3504 & 4294967295 < 1 else 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5713679
                                                                                                break
                                                                                            rax = 1548011021
                                                                                            rax = 1548011021 - cf & 4294967295
                                                                                            steps += 1
                                                                                            rip = 5714666
                                                                                        elif rip == 5708609:
                                                                                            rcx = rcx ^ 1548011021
                                                                                            _ma = rdx + (rcx << 2) & 18446744073709551615
                                                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                                            else:
                                                                                                wrmem(_ma, 4, (rax & 0xffffffff))
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714828
                                                                                                break
                                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                                            rax = 0
                                                                                            rdx = 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714856
                                                                                                break
                                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                                break
                                                                                            _a = rcx & 4294967295
                                                                                            cf = 1 if _a < 1547979718 else 0
                                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                            rsi = rdx * 665 & 4294967295
                                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                                            _v = rax
                                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                            rdx = 1345152
                                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                            rax = _v & 18446744073709551615
                                                                                            rdx = 5714828
                                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                                            steps += 1
                                                                                            rip = rax
                                                                                        elif rip == 5708624:
                                                                                            rdi = f_3744
                                                                                            rcx = 0
                                                                                            rdx = 0
                                                                                            _t = rdi
                                                                                            cf = 0
                                                                                            rcx = 1 if _t == 0 else 0
                                                                                            rdx = 1 if _t != 0 else 0
                                                                                            rcx = rcx + rdx & 4294967295
                                                                                            rbx = rcx * 4294966378 + rax & 4294967295
                                                                                            rdx = rdx + rax & 4294967295
                                                                                            _v = rdx
                                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                            rcx = 1345152
                                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                            rax = _v & 18446744073709551615
                                                                                            rcx = 5708624
                                                                                            rax = rax + 5708624 & 18446744073709551615
                                                                                            steps += 1
                                                                                            rip = rax
                                                                                        else:
                                                                                            raise KeyError(rip)
                                                                            else:
                                                                                if rip < 5709009:
                                                                                    if rip < 5708708:
                                                                                        if rip == 5708685:
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5708690
                                                                                                break
                                                                                            f_3744 = 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714828
                                                                                                break
                                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                                            rax = 0
                                                                                            rdx = 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714856
                                                                                                break
                                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                                break
                                                                                            _a = rcx & 4294967295
                                                                                            cf = 1 if _a < 1547979718 else 0
                                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                            rsi = rdx * 665 & 4294967295
                                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                                            _v = rax
                                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                            rdx = 1345152
                                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                            rax = _v & 18446744073709551615
                                                                                            rdx = 5714828
                                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                                            steps += 1
                                                                                            rip = rax
                                                                                        elif rip == 5708690:
                                                                                            f_3744 = 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714828
                                                                                                break
                                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                                            rax = 0
                                                                                            rdx = 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714856
                                                                                                break
                                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                                break
                                                                                            _a = rcx & 4294967295
                                                                                            cf = 1 if _a < 1547979718 else 0
                                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                            rsi = rdx * 665 & 4294967295
                                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                                            _v = rax
                                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                            rdx = 1345152
                                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                            rax = _v & 18446744073709551615
                                                                                            rdx = 5714828
                                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                                            steps += 1
                                                                                            rip = rax
                                                                                        else:
                                                                                            raise KeyError(rip)
                                                                                    else:
                                                                                        if rip == 5708708:
                                                                                            rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                                            rcx = r14 + rax + 1548011022 & 4294967295 ^ 1548011021
                                                                                            rax = rcx * 9427 & 4294967295
                                                                                            rcx = rcx * 18854 & 3096022042
                                                                                            rax = rax - rcx + 1548011021 & 4294967295 ^ 1548011021
                                                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                                            rax = rax - rcx & 4294967295
                                                                                            rcx = rax + rax & 55150
                                                                                            rax = rax - rcx + 1944873911 & 4294967295
                                                                                            rcx = (rax | 3812642044) ^ 279716611
                                                                                            rdx = rcx + rcx & 590850 ^ 2139060199
                                                                                            rcx = rcx + rdx + 1548011022 & 4294967295 ^ 1548011021
                                                                                            rdx = rcx * 964939861 & 4294967295 ^ 2147188701
                                                                                            rcx = (rcx * 1929879722 & 4294377402) + rdx & 4294967295
                                                                                            rdx = 0
                                                                                            rsi = 0
                                                                                            _a = rcx
                                                                                            cf = 1 if _a < 2147188701 else 0
                                                                                            rdx = 1 if _a != 2147188701 else 0
                                                                                            rsi = 1 if _a == 2147188701 else 0
                                                                                            rcx = rsi * 4294966578 & 4294967295
                                                                                            r13 = rdx + (rdx << 2) + rcx + rbx & 4294967295
                                                                                            rbx = rbx + rsi & 4294967295
                                                                                            _v = rbx
                                                                                            rcx = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                            rdx = 1345152
                                                                                            _v = (_ro1_i[rcx] if rcx < _ro1_n else ((_tmp := rdmem((1345152 + (rcx << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                            rcx = _v & 18446744073709551615
                                                                                            rdx = 5708708
                                                                                            rcx = rcx + 5708708 & 18446744073709551615
                                                                                            steps += 1
                                                                                            rip = rcx
                                                                                        elif rip == 5708934:
                                                                                            cf = 1 if f_3768 & 4294967295 < 1 else 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5713679
                                                                                                break
                                                                                            rax = 1548011021
                                                                                            rax = 1548011021 - cf & 4294967295
                                                                                            steps += 1
                                                                                            rip = 5714666
                                                                                        elif rip == 5708948:
                                                                                            rdi = f_3688
                                                                                            rax = 0
                                                                                            rdx = 0
                                                                                            _t = rdi
                                                                                            cf = 0
                                                                                            rax = 1 if _t == 0 else 0
                                                                                            rdx = 1 if _t != 0 else 0
                                                                                            rax = rax + rdx & 4294967295
                                                                                            rbx = rax * 4294966331 + rcx & 4294967295
                                                                                            rdx = rdx + rcx & 4294967295
                                                                                            _v = rdx
                                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                            rcx = 1345152
                                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                            rax = _v & 18446744073709551615
                                                                                            rcx = 5708948
                                                                                            rax = rax + 5708948 & 18446744073709551615
                                                                                            steps += 1
                                                                                            rip = rax
                                                                                        else:
                                                                                            raise KeyError(rip)
                                                                                else:
                                                                                    if rip < 5709653:
                                                                                        if rip == 5709009:
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5709014
                                                                                                break
                                                                                            f_3688 = 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714828
                                                                                                break
                                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                                            rax = 0
                                                                                            rdx = 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714856
                                                                                                break
                                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                                break
                                                                                            _a = rcx & 4294967295
                                                                                            cf = 1 if _a < 1547979718 else 0
                                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                            rsi = rdx * 665 & 4294967295
                                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                                            _v = rax
                                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                            rdx = 1345152
                                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                            rax = _v & 18446744073709551615
                                                                                            rdx = 5714828
                                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                                            steps += 1
                                                                                            rip = rax
                                                                                        elif rip == 5709014:
                                                                                            f_3688 = 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714828
                                                                                                break
                                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                                            rax = 0
                                                                                            rdx = 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5714856
                                                                                                break
                                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                                break
                                                                                            _a = rcx & 4294967295
                                                                                            cf = 1 if _a < 1547979718 else 0
                                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                            rsi = rdx * 665 & 4294967295
                                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                                            _v = rax
                                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                            rdx = 1345152
                                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                            rax = _v & 18446744073709551615
                                                                                            rdx = 5714828
                                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                                            steps += 1
                                                                                            rip = rax
                                                                                        elif rip == 5709338:
                                                                                            rcx = rcx & 3096022042
                                                                                            rax = rax - rcx + 1548011021 & 4294967295
                                                                                            steps += 1
                                                                                            rip = 5714666
                                                                                        else:
                                                                                            raise KeyError(rip)
                                                                                    else:
                                                                                        if rip == 5709653:
                                                                                            rcx = rax + rax & 26
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5709659
                                                                                                break
                                                                                            rcx = -rcx & 4294967295
                                                                                            rax = rax + rcx + 1548011021 & 4294967295
                                                                                            steps += 1
                                                                                            rip = 5714666
                                                                                        elif rip == 5709659:
                                                                                            rcx = -rcx & 4294967295
                                                                                            rax = rax + rcx + 1548011021 & 4294967295
                                                                                            steps += 1
                                                                                            rip = 5714666
                                                                                        elif rip == 5709676:
                                                                                            cf = 1 if f_3416 & 4294967295 < 1 else 0
                                                                                            steps += 1
                                                                                            if steps >= max_steps:
                                                                                                rip = 5713679
                                                                                                break
                                                                                            rax = 1548011021
                                                                                            rax = 1548011021 - cf & 4294967295
                                                                                            steps += 1
                                                                                            rip = 5714666
                                                                                        else:
                                                                                            raise KeyError(rip)
                                            else:
                                                if rip < 5711200:
                                                    if rip == 5710991:
                                                        rax = (f_80 & 4294967295) >> 16
                                                        rcx = f_872
                                                        rax = rax ^ 50071
                                                        rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                        rcx = f_3456
                                                        rax = rax ^ 1548011021
                                                        rdi = rcx + rax & 18446744073709551615
                                                        rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := 7412368) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                        rsi = rdmem(7409768, 8)
                                                        rdx = rdx & 254629208
                                                        rsi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rsi + rdx) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                        r8 = rsi + rdi + 254629210 & 4294967295
                                                        rdx = rdi & 4294967295
                                                        rsi = rsi + rdi + 254629212 & 4294967295
                                                        rdi = rdi << 5 & 4294967295
                                                        rdx = rdx - rdi & 4294967295
                                                        rdi = rdmem(7409832, 8)
                                                        rdx = ((rdx & -0x100) | ((rdx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + rax) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                        rax = rdi
                                                        rcx = 11524051076198265057
                                                        rax = rax ^ 11524051076198265057
                                                        rcx = rax
                                                        rbx = 13677957888112603344
                                                        rcx = rcx * 13677957888112603344 + r8 & 18446744073709551615
                                                        rcx = rcx + 13677957888112603344 & 18446744073709551615 & rax
                                                        rax = 2453762273
                                                        rdi = (rdi & 4294967295 ^ 2453762273) & rsi
                                                        rax = rdmem(7412376, 8)
                                                        rsi = 8101686539900007000
                                                        rax = rax ^ 8101686539900007000
                                                        rdx = ((rdx & -0x100) | ((rdx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rax + rcx) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                        rdx = ((rdx & -0x100) | ((rdx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rax + rdi) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                        rdx = rdx & -256 | rdx & 255 ^ 187
                                                        rax = rdx & 255
                                                        rcx = -(rax + rax & 26) & 4294967295
                                                        rax = rax + rcx + 1548011021 & 4294967295
                                                        r13 = r13 - 834 & 4294967295
                                                        steps += 1
                                                        rip = 5714666
                                                    else:
                                                        if rip == 5710498:
                                                            r13 = r13 - 900 & 4294967295
                                                            r8 = r8 & 4294967295 ^ 1979676662
                                                            r9 = r9 & 3959353324
                                                            rax = r9 + r8 - 1979667235 & 4294967295
                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            rax = rax - rcx & 4294967295
                                                            rcx = 1096864
                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                            rax = rax >> 14 & 65535 ^ 27235
                                                            rcx = -(rax + rax & 117396) & 4294967295
                                                            rax = rax + rcx + 723182922 & 4294967295 ^ 18677514
                                                            rcx = -(rax + rax & 335655364) & 4294967295
                                                            rax = rax + rcx + 194566370 & 4294967295
                                                            rcx = rax ^ 2111479357
                                                            f_212 = f_212 & 18446744069414584320 | rcx
                                                            rcx = f_872
                                                            rax = rax ^ 564025392
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rcx = f_3568
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5713827
                                                                break
                                                            rax = rax ^ 1548011021
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            steps += 1
                                                            rip = 5714666
                                                        else:
                                                            if rip == 5710146:
                                                                rbx = rbx - 984 & 4294967295
                                                                r8 = r8 & 4294967295 ^ 2644115231
                                                                r9 = (r9 & 993263166) + r8 & 4294967295
                                                                rax = r9 + r9 - 993244312 & 3096022042
                                                                r9 = r9 - rax - 1096094783 & 4294967295 ^ 1548011021
                                                                rax = ((r9 * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                r9 = r9 - rax & 4294967295
                                                                rax = 1096864
                                                                rcx = (_ro0_u[r9] if r9 < _ro0_n else rdmem((1096864 + (r9 << 2)) & 0xffffffffffffffff, 4))
                                                                rax = rcx >> 30
                                                                rcx = rcx << 2 & 4294967295 ^ 1897076788
                                                                rdx = -(rcx + rcx & 3096022040) & 4294967295
                                                                rcx = rcx + rdx + 1548011021 & 4294967295 ^ 1548011021
                                                                rax = (rax | rcx) ^ 1
                                                                rdx = rax & 111409151
                                                                rcx = rcx & 2113552 ^ rdx
                                                                rcx = -(rcx + rcx) & 4294967295
                                                                rax = (rax + rcx + 109295599 & 4294967295) >> 16 ^ 34657
                                                                rcx = f_872
                                                                r10 = r10 - 1743780722 & 4294967295
                                                                rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                f_212 = f_212 & 18446744069414584320 | rax
                                                                rax = rax & -256 | rax & 255 ^ 89
                                                                rcx = f_3672
                                                                rdx = rdx ^ 1548011021
                                                                wrmem(((rcx + rdx) & 0xffffffffffffffff), 1, (rax & 0xff))
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714828
                                                                    break
                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                rax = 0
                                                                rdx = 0
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714856
                                                                    break
                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                    break
                                                                _a = rcx & 4294967295
                                                                cf = 1 if _a < 1547979718 else 0
                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                rsi = rdx * 665 & 4294967295
                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                rax = rbx + rdx + 660 & 4294967295
                                                                _v = rax
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                rdx = 1345152
                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v & 18446744073709551615
                                                                rdx = 5714828
                                                                rax = rax + 5714828 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip == 5709848:
                                                                    if use_hooks:
                                                                        rk[r10] = rdmem((r8 + (rcx << 2)) & 0xffffffffffffffff, 4)
                                                                    rdx = ((rdx & 0xffffffff) ^ (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((r8 + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))))
                                                                    rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := 7412368) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rsi = rdmem(7409768, 8)
                                                                    rcx = rcx & 578459292
                                                                    rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rsi + rcx) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rsi = rcx + rdi + 578459294 & 4294967295
                                                                    rcx = rcx + rdi + 578459296 & 4294967295
                                                                    rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := 7409832) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rax = 2453762273
                                                                    rdi = rdi ^ 2453762273
                                                                    rsi = rsi & rdi
                                                                    rcx = rcx & rdi
                                                                    rdi = rdmem(7412376, 8)
                                                                    rax = 8101686539900007000
                                                                    rdi = rdi ^ 8101686539900007000
                                                                    rdx = (rdx ^ (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdi + rsi) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))))
                                                                    rdx = (rdx ^ (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdi + rcx) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))))
                                                                    rdx = rdx ^ 142931652
                                                                    _ma = r9 + (r10 << 2) & 18446744073709551615
                                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                        vreg[(_ma - 1075838976) >> 2] = rdx
                                                                    else:
                                                                        wrmem(_ma, 4, rdx)
                                                                    rbx = rbx - 847 & 4294967295
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714828
                                                                        break
                                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                                    rax = 0
                                                                    rdx = 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5714856
                                                                        break
                                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                        break
                                                                    _a = rcx & 4294967295
                                                                    cf = 1 if _a < 1547979718 else 0
                                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                    rsi = rdx * 665 & 4294967295
                                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                                    rax = rbx + rdx + 660 & 4294967295
                                                                    _v = rax
                                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                    rdx = 1345152
                                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v & 18446744073709551615
                                                                    rdx = 5714828
                                                                    rax = rax + 5714828 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                else:
                                                                    if rip == 5710653:
                                                                        rdx = rdx - 705 & 4294967295
                                                                        rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                        rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                                                        rcx = rax * 9427 & 4294967295 ^ 4261126587
                                                                        rax = (rax * 18854 & 4227285878) + rcx + 33840709 & 4294967295
                                                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                        rax = rax - rcx & 4294967295
                                                                        rcx = 1096864
                                                                        rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                        rax = rax >> 14 & 65535 ^ 28947
                                                                        rcx = -(rax + rax & 49118) & 4294967295
                                                                        rax = rax + rcx + 915103727 & 4294967295
                                                                        rcx = f_872
                                                                        rax = rax ^ 915136013
                                                                        rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        rax = rax ^ 1548011021
                                                                        rcx = f_408
                                                                        rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + rax) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                                                        rcx = rax + rax & 26
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5710812
                                                                            break
                                                                        rcx = -rcx & 4294967295
                                                                        rax = rax + rcx + 1548011021 & 4294967295
                                                                        r13 = rdx & 4294967295
                                                                        steps += 1
                                                                        rip = 5714666
                                                                    else:
                                                                        if rip < 5710484:
                                                                            if rip == 5709957:
                                                                                cf = 1 if f_3448 & 4294967295 < 1 else 0
                                                                                rax = 1548011021
                                                                                rax = 1548011021 - cf & 4294967295
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5711716
                                                                                    break
                                                                                r13 = rcx & 4294967295
                                                                                steps += 1
                                                                                rip = 5714666
                                                                            elif rip == 5710362:
                                                                                rbx = rbx - 803 & 4294967295
                                                                                rax = 1 + r14 & 4294967295
                                                                                rcx = rax ^ 2670548607
                                                                                rax = (rcx + ((rax & 523064959) << 1)) * 9427 + 1836570963 & 4294967295
                                                                                rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                                rax = rax - rcx & 4294967295
                                                                                rcx = 1096864
                                                                                rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                                rax = rax << 2 & 4294967295 ^ 1897076788
                                                                                rcx = -(rax + rax & 3096022040) & 4294967295
                                                                                rax = (rax + rcx + 1548011021 & 4294967295) >> 16
                                                                                rcx = f_872
                                                                                rax = rax ^ 56742
                                                                                rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                                rdi = rdi ^ 1548011021
                                                                                rax = alloc(rdi)
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5710484
                                                                                    break
                                                                                f_3664 = rax
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            else:
                                                                                raise KeyError(rip)
                                                                        else:
                                                                            if rip == 5710484:
                                                                                f_3664 = rax
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714828
                                                                                    break
                                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                                rax = 0
                                                                                rdx = 0
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5714856
                                                                                    break
                                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                    break
                                                                                _a = rcx & 4294967295
                                                                                cf = 1 if _a < 1547979718 else 0
                                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                                rsi = rdx * 665 & 4294967295
                                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                                rax = rbx + rdx + 660 & 4294967295
                                                                                _v = rax
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rdx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rdx = 5714828
                                                                                rax = rax + 5714828 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            elif rip == 5710812:
                                                                                rcx = -rcx & 4294967295
                                                                                rax = rax + rcx + 1548011021 & 4294967295
                                                                                r13 = rdx & 4294967295
                                                                                steps += 1
                                                                                rip = 5714666
                                                                            elif rip == 5710832:
                                                                                r8 = r8 & 4294967295 ^ 4242500240
                                                                                r9 = r9 & 4190033184
                                                                                rax = r8 + r9 & 4294967295
                                                                                rcx = rax + rax + 377157894 & 3096022042
                                                                                rax = (rax - rcx - 410893680 & 4294967295 | 2011381184) ^ 134529549
                                                                                rcx = rax + rax & 1049638 ^ 1027206399
                                                                                rax = rax + rcx + 1634405268 & 4294967295 ^ 1634405267
                                                                                rcx = rax * 2832667313 & 4294967295 ^ 4160612213
                                                                                rax = (rax * 1370367330 & 4026257130) + rcx & 4294967295
                                                                                rcx = 0
                                                                                rdx = 0
                                                                                _a = rax
                                                                                cf = 1 if _a < 4160612213 else 0
                                                                                rcx = 1 if _a != 4160612213 else 0
                                                                                rdx = 1 if _a == 4160612213 else 0
                                                                                rax = rdx * 4294967122 & 4294967295
                                                                                r13 = rax + (rcx << 1) + rbx & 4294967295
                                                                                rbx = rbx + rdx & 4294967295
                                                                                _v = rbx
                                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                                rcx = 1345152
                                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                                rax = _v & 18446744073709551615
                                                                                rcx = 5710832
                                                                                rax = rax + 5710832 & 18446744073709551615
                                                                                steps += 1
                                                                                rip = rax
                                                                            else:
                                                                                raise KeyError(rip)
                                                else:
                                                    if rip < 5712251:
                                                        if rip == 5711200:
                                                            r13 = r13 - 830 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                            rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                                            rcx = rax * 9427 & 4294967295
                                                            rax = rax * 18854 & 3096022042
                                                            rcx = rcx - rax + 1548011021 & 4294967295 ^ 1548011021
                                                            rax = ((rcx * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            rcx = rcx - rax & 4294967295
                                                            rax = (_ro0_u[rcx] if rcx < _ro0_n else rdmem((1096864 + (rcx << 2)) & 0xffffffffffffffff, 4))
                                                            rax = rax >> 14 & 65535 ^ 28947
                                                            rcx = -(rax + rax & 93628) & 4294967295
                                                            rax = rax + rcx + 107394782 & 4294967295 ^ 107362108
                                                            rcx = f_872
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rcx = f_3696
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5713827
                                                                break
                                                            rax = rax ^ 1548011021
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            steps += 1
                                                            rip = 5714666
                                                        else:
                                                            if rip == 5712043:
                                                                rcx = rcx - 843 & 4294967295
                                                                r8 = r8 & 4294967295 ^ 2142860869
                                                                r9 = r9 & 4285721738
                                                                rax = r9 + r8 - 2142851442 & 4294967295
                                                                rdx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                rax = rax - rdx & 4294967295
                                                                rdx = -(rax + rax & 100760) & 4294967295
                                                                rax = rax + rdx + 137348300 & 4294967295 ^ 137348300
                                                                rdx = 1096864
                                                                rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                rdx = rax >> 30 ^ 2136995615
                                                                rsi = rax >> 31
                                                                rax = rax << 2 & 4294967295 ^ 1897076788
                                                                rdi = -(rax + rax & 3096022040) & 4294967295
                                                                rax = rax + rdi + 1548011021 & 4294967295
                                                                rdi = f_872
                                                                r10 = r10 - 1743780722 & 4294967295
                                                                rbx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdi + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                rax = rax ^ 1548011021
                                                                rdx = rdx + (rsi << 2) & 4294967295
                                                                rax = rax + rdx - 2136995614 & 4294967295
                                                                rdx = rax + rax & 3096022042
                                                                rax = (rax - rdx + 1548011021 & 4294967295) >> 16 ^ 56742
                                                                rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                rdx = f_3448
                                                                rbx = rbx ^ 1548011021
                                                                _ma = rdx + (rbx << 2) & 18446744073709551615
                                                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                    vreg[(_ma - 1075838976) >> 2] = rax
                                                                else:
                                                                    wrmem(_ma, 4, rax)
                                                                rbx = rcx
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714828
                                                                    break
                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                rax = 0
                                                                rdx = 0
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714856
                                                                    break
                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                    break
                                                                _a = rcx & 4294967295
                                                                cf = 1 if _a < 1547979718 else 0
                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                rsi = rdx * 665 & 4294967295
                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                rax = rbx + rdx + 660 & 4294967295
                                                                _v = rax
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                rdx = 1345152
                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v & 18446744073709551615
                                                                rdx = 5714828
                                                                rax = rax + 5714828 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip < 5711726:
                                                                    if rip < 5711419:
                                                                        if rip == 5711353:
                                                                            rdi = f_3520
                                                                            rcx = 0
                                                                            rdx = 0
                                                                            _t = rdi
                                                                            cf = 0
                                                                            rcx = 1 if _t == 0 else 0
                                                                            rdx = 1 if _t != 0 else 0
                                                                            rcx = rcx + rdx & 4294967295
                                                                            rbx = rcx * 4294966564 + rax & 4294967295
                                                                            rdx = rdx + rax & 4294967295
                                                                            _v = rdx
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rcx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rcx = 5711353
                                                                            rax = rax + 5711353 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5711414:
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5711419
                                                                                break
                                                                            f_3520 = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            raise KeyError(rip)
                                                                    else:
                                                                        if rip == 5711419:
                                                                            f_3520 = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5711716:
                                                                            r13 = rcx & 4294967295
                                                                            steps += 1
                                                                            rip = 5714666
                                                                        else:
                                                                            raise KeyError(rip)
                                                                else:
                                                                    if rip < 5712014:
                                                                        if rip == 5711726:
                                                                            cf = 1 if f_3656 & 4294967295 < 1 else 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5713679
                                                                                break
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5714666
                                                                        elif rip == 5711740:
                                                                            r8 = r8 & 4294967295 ^ 800831452
                                                                            r9 = r9 & 1601662904
                                                                            rax = r9 + r8 - 800822025 & 4294967295
                                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                            rax = rax - rcx & 4294967295
                                                                            rcx = 1096864
                                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                            rcx = rax >> 30
                                                                            rax = rax << 2 & 4294967295 ^ 1897076788
                                                                            rdx = -(rax + rax & 1595825368) & 4294967295
                                                                            rax = rax + rdx + 797912685 & 4294967295
                                                                            rdx = (rax ^ 797912685 | rcx) ^ 1
                                                                            rcx = rdx & 2088071133
                                                                            rax = rax & 1343225872 ^ rcx
                                                                            rax = -(rax + rax) & 4294967295
                                                                            rcx = rdx + rax + 744845261 & 4294967295 ^ 2911357764
                                                                            _v = rcx
                                                                            rcx = (_v << 14 | _v >> 18) & 4294967295
                                                                            rbx = rbx - 675 & 4294967295
                                                                            rax = rcx >> 30
                                                                            rdx = rcx >> 29 & 4294967292
                                                                            rax = rax - rdx + 1111343706 & 4294967295
                                                                            rdx = rcx << 2 & 4294967295
                                                                            rcx = rcx << 3 & 46520
                                                                            rdx = rdx - rcx + 56031 & 65532 ^ 61336
                                                                            rcx = -(rdx + rdx & 70608) + rdx & 4294967295
                                                                            rcx = rcx + 1515096553 & 4294967295 ^ 2373955049
                                                                            rdx = -(rcx + rcx & 2219165160) & 4294967295
                                                                            rcx = rcx + rdx + 1659036405 & 4294967295
                                                                            rax = rax ^ 1111343706
                                                                            rcx = rcx ^ 3050566577 | rax
                                                                            rax = f_872
                                                                            rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                            rdi = rdi ^ 1548011021
                                                                            rax = alloc(rdi)
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5712014
                                                                                break
                                                                            f_3712 = rax
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        else:
                                                                            raise KeyError(rip)
                                                                    else:
                                                                        if rip == 5712014:
                                                                            f_3712 = rax
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714828
                                                                                break
                                                                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                            rcx = r14 + rax + 1548011023 & 4294967295
                                                                            rax = 0
                                                                            rdx = 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5714856
                                                                                break
                                                                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                                break
                                                                            _a = rcx & 4294967295
                                                                            cf = 1 if _a < 1547979718 else 0
                                                                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                            rsi = rdx * 665 & 4294967295
                                                                            r13 = rax * 639 + rbx + rsi & 4294967295
                                                                            rax = rbx + rdx + 660 & 4294967295
                                                                            _v = rax
                                                                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                            rdx = 1345152
                                                                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v & 18446744073709551615
                                                                            rdx = 5714828
                                                                            rax = rax + 5714828 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5712027:
                                                                            cf = 1 if f_3664 & 4294967295 < 1 else 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5713679
                                                                                break
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5714666
                                                                        else:
                                                                            raise KeyError(rip)
                                                    else:
                                                        if rip == 5712251:
                                                            r13 = r13 - 932 & 4294967295
                                                            r8 = r8 & 4294967295 ^ 4122143583
                                                            r9 = r9 & 3949319870
                                                            rax = r9 + r8 + 172833140 & 4294967295
                                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                            rax = rax - rcx & 4294967295
                                                            rcx = -(rax + rax & 101402) & 4294967295
                                                            rax = rax + rcx + 1548011021 & 4294967295 ^ 1548011021
                                                            rcx = 1096864
                                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                            rax = rax >> 14 & 65535
                                                            rcx = f_872
                                                            rax = rax ^ 61681
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            rcx = f_3656
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5713827
                                                                break
                                                            rax = rax ^ 1548011021
                                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                            steps += 1
                                                            rip = 5714666
                                                        else:
                                                            if rip == 5712645:
                                                                r13 = r13 - 798 & 4294967295
                                                                rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                                                rcx = rax * 9427 & 4294967295 ^ 1875376538
                                                                rax = rax * 18854 & 3750753076
                                                                rdx = rax + rcx - 1875376538 & 4294967295
                                                                rax = ((rdx * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                rdx = rdx - rax & 4294967295
                                                                rax = f_872
                                                                r10 = r10 - 1743780722 & 4294967295
                                                                rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                rsi = 1096864
                                                                rdx = (_ro0_u[rdx] if rdx < _ro0_n else rdmem((1096864 + (rdx << 2)) & 0xffffffffffffffff, 4))
                                                                rdx = rdx >> 14 & 65535 ^ 41993
                                                                rsi = -(rdx + rdx & 102864) & 4294967295
                                                                rdx = rdx + rsi + 273008872 & 4294967295 ^ 6671866
                                                                rsi = -(rdx + rdx & 537240) & 4294967295
                                                                rdx = rdx + rsi + 596384076 & 4294967295 ^ 866928806
                                                                rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rax + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                rdx = f_3688
                                                                rcx = rcx ^ 1548011021
                                                                _ma = rdx + (rcx << 2) & 18446744073709551615
                                                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                    vreg[(_ma - 1075838976) >> 2] = rax
                                                                else:
                                                                    wrmem(_ma, 4, rax)
                                                                rbx = r13
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714828
                                                                    break
                                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                                rax = 0
                                                                rdx = 0
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5714856
                                                                    break
                                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                    break
                                                                _a = rcx & 4294967295
                                                                cf = 1 if _a < 1547979718 else 0
                                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                rsi = rdx * 665 & 4294967295
                                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                                rax = rbx + rdx + 660 & 4294967295
                                                                _v = rax
                                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                rdx = 1345152
                                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v & 18446744073709551615
                                                                rdx = 5714828
                                                                rax = rax + 5714828 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip == 5712456:
                                                                    rbx = rbx - 980 & 4294967295
                                                                    r8 = r8 & 4294967295 ^ 2070925208
                                                                    r9 = r9 & 4141850416
                                                                    rax = r9 + r8 - 2070915781 & 4294967295
                                                                    rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                    rax = rax - rcx & 4294967295
                                                                    rcx = 1096864
                                                                    rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                    rcx = rax ^ 474269197
                                                                    rax = rax ^ 1073741824
                                                                    rax = (rax >> 30 | rcx << 2) & 4294967295
                                                                    rcx = rax & 65535
                                                                    rax = rax >> 16
                                                                    rcx = rcx ^ 59245
                                                                    rdx = -(rcx + rcx & 84674) & 4294967295
                                                                    rcx = rcx + rdx + 18261345 & 4294967295 ^ 45524357
                                                                    rdx = -(rcx + rcx & 4637036) & 4294967295
                                                                    rcx = rcx + rdx + 1747148982 & 4294967295
                                                                    rdx = f_872
                                                                    rax = rax ^ 33250
                                                                    rcx = rcx ^ 1803756470
                                                                    _a = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rax = rax & -256 | (1 if _a != 1548011021 else 0)
                                                                    _a = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                    rcx = rcx & -256 | (1 if _a != 1548011021 else 0)
                                                                    rcx = rcx & -256 | rcx & 255 & (rax & 255)
                                                                    rax = rcx & 255 ^ 1548011021
                                                                    r13 = rbx
                                                                    steps += 1
                                                                    rip = 5714666
                                                                else:
                                                                    if rip == 5712370:
                                                                        rdi = f_3712
                                                                        rax = 0
                                                                        rcx = 0
                                                                        _t = rdi
                                                                        cf = 0
                                                                        rax = 1 if _t == 0 else 0
                                                                        rcx = 1 if _t != 0 else 0
                                                                        rax = rax + rcx & 4294967295
                                                                        rbx = rax * 4294966561 + r13 & 4294967295
                                                                        rcx = rcx + r13 & 4294967295
                                                                        _v = rcx
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rcx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5712370
                                                                        rax = rax + 5712370 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5712432:
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5712437
                                                                            break
                                                                        f_3712 = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5712437:
                                                                        f_3712 = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                    else:
                        if rip == 5714752:
                            rbx = rbx - 5 & 4294967295
                            rax = rax & 255 ^ 117
                            rcx = -(rax + rax & 34) & 4294967295
                            rax = rax + rcx + 123929873 & 4294967295 ^ 57894169
                            rcx = -(rax + rax & 136351612) & 4294967295
                            rax = rax + rcx + 1423499198 & 4294967295 ^ 210532803
                            steps += 1
                            if steps >= max_steps:
                                rip = 5714809
                                break
                            rbx = rbx - 658 & 4294967295
                            rcx = f_872
                            rdx = r10 & 4294967295
                            _ma = rcx + (rdx << 2) & 18446744073709551615
                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                            else:
                                wrmem(_ma, 4, (rax & 0xffffffff))
                            steps += 1
                            if steps >= max_steps:
                                rip = 5714828
                                break
                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                            rcx = r14 + rax + 1548011023 & 4294967295
                            rax = 0
                            rdx = 0
                            steps += 1
                            if steps >= max_steps:
                                rip = 5714856
                                break
                            if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                break
                            _a = rcx & 4294967295
                            cf = 1 if _a < 1547979718 else 0
                            rax = rax & -256 | (1 if _a != 1547979718 else 0)
                            rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                            rsi = rdx * 665 & 4294967295
                            r13 = rax * 639 + rbx + rsi & 4294967295
                            rax = rbx + rdx + 660 & 4294967295
                            _v = rax
                            rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                            rdx = 1345152
                            _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                            rax = _v & 18446744073709551615
                            rdx = 5714828
                            rax = rax + 5714828 & 18446744073709551615
                            steps += 1
                            rip = rax
                        else:
                            if rip == 5714809:
                                rbx = rbx - 658 & 4294967295
                                rcx = f_872
                                rdx = r10 & 4294967295
                                _ma = rcx + (rdx << 2) & 18446744073709551615
                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                    vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                else:
                                    wrmem(_ma, 4, (rax & 0xffffffff))
                                steps += 1
                                if steps >= max_steps:
                                    rip = 5714828
                                    break
                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                rcx = r14 + rax + 1548011023 & 4294967295
                                rax = 0
                                rdx = 0
                                steps += 1
                                if steps >= max_steps:
                                    rip = 5714856
                                    break
                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                    break
                                _a = rcx & 4294967295
                                cf = 1 if _a < 1547979718 else 0
                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                rsi = rdx * 665 & 4294967295
                                r13 = rax * 639 + rbx + rsi & 4294967295
                                rax = rbx + rdx + 660 & 4294967295
                                _v = rax
                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                rdx = 1345152
                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                rax = _v & 18446744073709551615
                                rdx = 5714828
                                rax = rax + 5714828 & 18446744073709551615
                                steps += 1
                                rip = rax
                            else:
                                if rip == 5713135:
                                    r13 = r13 - 1000 & 4294967295
                                    r8 = r8 & 4294967295 ^ 4075813951
                                    r9 = r9 & 3856660606
                                    rax = r9 + r8 + 219162772 & 4294967295
                                    rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                    rax = rax - rcx & 4294967295
                                    rcx = 1096864
                                    rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                    rcx = rax << 2 & 4294967295 ^ 1897076788
                                    rdx = -(rcx + rcx & 3096022040) & 4294967295
                                    rcx = rcx + rdx + 1548011021 & 4294967295
                                    rax = rax >> 30
                                    rcx = rcx ^ 1548011021 | rax
                                    rax = rcx ^ 1
                                    rdx = rax & 1673783039
                                    rcx = rcx & 1082245154 ^ rdx
                                    rcx = -(rcx + rcx) & 4294967295
                                    rax = rax + rcx + 591537885 & 4294967295
                                    rcx = rax & 65535 ^ 60694
                                    rdx = -(rcx + rcx & 38612) & 4294967295
                                    rcx = rcx + rdx - 532788374 & 4294967295 ^ 1647012648
                                    rdx = -(rcx + rcx & 100258) & 4294967295
                                    rcx = rcx + rdx - 779566127 & 4294967295
                                    rax = rax >> 16 ^ 41632
                                    rdx = f_872
                                    rcx = rcx ^ 1402834129
                                    rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                    f_212 = f_212 & 18446744069414584320 | rcx
                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                    rdx = 1548011021
                                    rax = rax ^ 1548011021
                                    rcx = (rcx ^ 1548011021) & rax
                                    rax = -(rcx + rcx & 3096022042) + rcx & 4294967295
                                    rax = rax + 1548011021 & 4294967295
                                    steps += 1
                                    rip = 5714666
                                else:
                                    if rip == 5712850:
                                        r13 = r13 - 887 & 4294967295
                                        r8 = r8 & 4294967295 ^ 402484715
                                        r9 = r9 & 804969430
                                        rax = r9 + r8 - 402475288 & 4294967295
                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                        rax = rax - rcx & 4294967295
                                        rcx = 1096864
                                        rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                        rcx = rax ^ 474269197
                                        rax = rax ^ 1073741824
                                        rax = (rax >> 30 | rcx << 2) & 4294967295
                                        rcx = rax & 65535 ^ 61686
                                        rdx = -(rcx + rcx & 77642) & 4294967295
                                        rcx = rcx + rdx + 182359973 & 4294967295 ^ 105546690
                                        rdx = -(rcx + rcx & 153972032) & 4294967295
                                        rcx = rcx + rdx + 93763232 & 4294967295
                                        rax = rax >> 16
                                        rdx = f_872
                                        rax = rax ^ 33250
                                        rcx = rcx ^ 151189176
                                        rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                        rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                        rdx = 1548011021
                                        rax = rax ^ 1548011021
                                        f_212 = f_212 & 18446744069414584320 | rcx
                                        rcx = rcx ^ 1548011021
                                        rdx = 0
                                        _d = rcx
                                        _n = rax
                                        _q = _n // _d
                                        _r = _n % _d
                                        rax = _q & 4294967295
                                        rdx = _r & 4294967295
                                        rax = -(rdx + rdx & 3096022042) + rdx & 4294967295
                                        rax = rax + 1548011021 & 4294967295
                                        steps += 1
                                        rip = 5714666
                                    else:
                                        if rip == 5714446:
                                            rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                            rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                            rcx = rax * 9427 & 4294967295 ^ 2034871965
                                            rax = (rax * 18854 & 4069743930) + rcx - 2034871965 & 4294967295
                                            rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                            rax = rax - rcx & 4294967295
                                            rcx = -(rax + rax & 101402) & 4294967295
                                            rax = rax + rcx + 1548011021 & 4294967295 ^ 1548011021
                                            rcx = 1096864
                                            rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                            rax = rax >> 14 & 65535 ^ 12912
                                            rcx = -(rax + rax & 97060) & 4294967295
                                            rax = rax + rcx + 469286290 & 4294967295 ^ 200851377
                                            rcx = -(rax + rax & 536922118) & 4294967295
                                            rax = rax + rcx + 2108711939 & 4294967295 ^ 1840293025
                                            rcx = f_872
                                            rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                            f_212 = f_212 & 18446744069414584320 | rax
                                            rcx = f_3560
                                            rax = rax ^ 1548011021
                                            rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + rax) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                            rax = rax ^ 115
                                            rcx = -(rax + rax & 26) & 4294967295
                                            rax = rax + rcx + 1548011021 & 4294967295
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5714663
                                                break
                                            r13 = r15
                                            steps += 1
                                            rip = 5714666
                                        else:
                                            if rip == 5714828:
                                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                rcx = r14 + rax + 1548011023 & 4294967295
                                                rax = 0
                                                rdx = 0
                                                steps += 1
                                                if steps >= max_steps:
                                                    rip = 5714856
                                                    break
                                                if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                    break
                                                _a = rcx & 4294967295
                                                cf = 1 if _a < 1547979718 else 0
                                                rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                rsi = rdx * 665 & 4294967295
                                                r13 = rax * 639 + rbx + rsi & 4294967295
                                                rax = rbx + rdx + 660 & 4294967295
                                                _v = rax
                                                rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                rdx = 1345152
                                                _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                rax = _v & 18446744073709551615
                                                rdx = 5714828
                                                rax = rax + 5714828 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5713843:
                                                    r13 = r13 - 775 & 4294967295
                                                    r8 = r8 & 4294967295 ^ 2079948783
                                                    r9 = r9 & 4159897566
                                                    rax = r9 + r8 - 2079939356 & 4294967295
                                                    rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                    rax = rax - rcx & 4294967295
                                                    rcx = -(rax + rax & 101402) & 4294967295
                                                    rax = rax + rcx + 1548011021 & 4294967295 ^ 1548011021
                                                    rcx = 1096864
                                                    rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                    rax = rax >> 14 & 65535 ^ 28947
                                                    rcx = -(rax + rax & 117288) & 4294967295
                                                    rax = rax + rcx + 358671636 & 4294967295 ^ 358638838
                                                    rcx = f_872
                                                    r10 = r10 - 1743780722 & 4294967295
                                                    rdx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                    rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                    rcx = f_3712
                                                    steps += 1
                                                    if steps >= max_steps:
                                                        rip = 5713987
                                                        break
                                                    rdx = rdx ^ 1548011021
                                                    _ma = rcx + (rdx << 2) & 18446744073709551615
                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                        vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                    else:
                                                        wrmem(_ma, 4, (rax & 0xffffffff))
                                                    rbx = r13
                                                    steps += 1
                                                    if steps >= max_steps:
                                                        rip = 5714828
                                                        break
                                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                    rcx = r14 + rax + 1548011023 & 4294967295
                                                    rax = 0
                                                    rdx = 0
                                                    steps += 1
                                                    if steps >= max_steps:
                                                        rip = 5714856
                                                        break
                                                    if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                        break
                                                    _a = rcx & 4294967295
                                                    cf = 1 if _a < 1547979718 else 0
                                                    rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                    rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                    rsi = rdx * 665 & 4294967295
                                                    r13 = rax * 639 + rbx + rsi & 4294967295
                                                    rax = rbx + rdx + 660 & 4294967295
                                                    _v = rax
                                                    rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                    rdx = 1345152
                                                    _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v & 18446744073709551615
                                                    rdx = 5714828
                                                    rax = rax + 5714828 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5714007:
                                                        rbx = rbx - 870 & 4294967295
                                                        r8 = r8 & 4294967295 ^ 788004079
                                                        r9 = r9 & 1576008158
                                                        rax = r9 + r8 - 787994652 & 4294967295
                                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                        rax = rax - rcx & 4294967295
                                                        rcx = 1096864
                                                        rdx = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                        rcx = f_872
                                                        r10 = r10 - 1743780722 & 4294967295
                                                        rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (r10 << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                        rdx = rdx >> 14 & 65535 ^ 64433
                                                        rsi = -(rdx + rdx & 115408) & 4294967295
                                                        rdx = rdx + rsi + 619635048 & 4294967295 ^ 145386344
                                                        rsi = -(rdx + rdx & 134345362) & 4294967295
                                                        rdx = rdx + rsi + 1413019977 & 4294967295 ^ 2021423113
                                                        rcx = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rdx << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                        f_212 = f_212 & 18446744069414584320 | rcx
                                                        rdx = f_3656
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5714161
                                                            break
                                                        rax = rax ^ 1548011021
                                                        _ma = rdx + (rax << 2) & 18446744073709551615
                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                            vreg[(_ma - 1075838976) >> 2] = (rcx & 0xffffffff)
                                                        else:
                                                            wrmem(_ma, 4, (rcx & 0xffffffff))
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5714828
                                                            break
                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                        rax = 0
                                                        rdx = 0
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5714856
                                                            break
                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                            break
                                                        _a = rcx & 4294967295
                                                        cf = 1 if _a < 1547979718 else 0
                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                        rsi = rdx * 665 & 4294967295
                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                        rax = rbx + rdx + 660 & 4294967295
                                                        _v = rax
                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                        rdx = 1345152
                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v & 18446744073709551615
                                                        rdx = 5714828
                                                        rax = rax + 5714828 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip < 5713987:
                                                            if rip < 5713588:
                                                                if rip < 5713116:
                                                                    if rip == 5713052:
                                                                        rdi = f_3384
                                                                        rax = 0
                                                                        rdx = 0
                                                                        _t = rdi
                                                                        cf = 0
                                                                        rax = 1 if _t == 0 else 0
                                                                        rdx = 1 if _t != 0 else 0
                                                                        rax = rax + rdx & 4294967295
                                                                        rbx = rax * 4294966607 + rcx & 4294967295
                                                                        rdx = rdx + rcx & 4294967295
                                                                        _v = rdx
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rcx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5713052
                                                                        rax = rax + 5713052 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5713111:
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5713116
                                                                            break
                                                                        f_3384 = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                                                else:
                                                                    if rip == 5713116:
                                                                        f_3384 = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5713393:
                                                                        r15 = r15 - 818 & 4294967295
                                                                        rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                        rax = rax + r14 + 1548011022 & 4294967295 ^ 1548011021
                                                                        rcx = rax * 9427 & 4294967295 ^ 1778113406
                                                                        rax = (rax * 18854 & 3556226812) + rcx - 1778113406 & 4294967295
                                                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                        rax = rax - rcx & 4294967295
                                                                        rcx = 1096864
                                                                        rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                        rax = rax >> 14 & 65535 ^ 7169
                                                                        rcx = -(rax + rax & 64406) & 4294967295
                                                                        rax = rax + rcx + 1894481355 & 4294967295 ^ 837760219
                                                                        rcx = -(rax + rax & 2181399342) & 4294967295
                                                                        rax = rax + rcx + 1703068055 & 4294967295 ^ 612787319
                                                                        rcx = f_872
                                                                        rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        f_212 = f_212 & 18446744069414584320 | rdi
                                                                        rdi = rdi ^ 1548011021
                                                                        rax = alloc(rdi)
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5713571
                                                                            break
                                                                        f_3744 = rax
                                                                        rbx = r15
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5713571:
                                                                        f_3744 = rax
                                                                        rbx = r15
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                                            else:
                                                                if rip < 5713671:
                                                                    if rip == 5713588:
                                                                        rdi = f_3424
                                                                        rax = 0
                                                                        rcx = 0
                                                                        _t = rdi
                                                                        cf = 0
                                                                        rax = 1 if _t == 0 else 0
                                                                        rcx = 1 if _t != 0 else 0
                                                                        rax = rax + rcx & 4294967295
                                                                        rbx = rax * 4294966390 + r13 & 4294967295
                                                                        rcx = rcx + r13 & 4294967295
                                                                        _v = rcx
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rcx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5713588
                                                                        rax = rax + 5713588 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5713649:
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5713654
                                                                            break
                                                                        f_3424 = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5713654:
                                                                        f_3424 = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                                                else:
                                                                    if rip == 5713671:
                                                                        cf = 1 if f_3696 & 4294967295 < 1 else 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5713679
                                                                            break
                                                                        rax = 1548011021
                                                                        rax = 1548011021 - cf & 4294967295
                                                                        steps += 1
                                                                        rip = 5714666
                                                                    elif rip == 5713679:
                                                                        rax = 1548011021
                                                                        rax = 1548011021 - cf & 4294967295
                                                                        steps += 1
                                                                        rip = 5714666
                                                                    elif rip == 5713827:
                                                                        rax = rax ^ 1548011021
                                                                        rax = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        steps += 1
                                                                        rip = 5714666
                                                                    else:
                                                                        raise KeyError(rip)
                                                        else:
                                                            if rip < 5714663:
                                                                if rip < 5714178:
                                                                    if rip == 5713987:
                                                                        rdx = rdx ^ 1548011021
                                                                        _ma = rcx + (rdx << 2) & 18446744073709551615
                                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                            vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                        else:
                                                                            wrmem(_ma, 4, (rax & 0xffffffff))
                                                                        rbx = r13
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5714161:
                                                                        rax = rax ^ 1548011021
                                                                        _ma = rdx + (rax << 2) & 18446744073709551615
                                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                            vreg[(_ma - 1075838976) >> 2] = (rcx & 0xffffffff)
                                                                        else:
                                                                            wrmem(_ma, 4, (rcx & 0xffffffff))
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                                                else:
                                                                    if rip == 5714178:
                                                                        rax = rdi & 65535
                                                                        rcx = 0
                                                                        rdx = 0
                                                                        _a = rax
                                                                        cf = 1 if _a < 10111 else 0
                                                                        rcx = 1 if _a != 10111 else 0
                                                                        rdx = 1 if _a == 10111 else 0
                                                                        rax = rdx + (rdx << 3) & 4294967295
                                                                        r15 = rcx * 4294966641 + rax + rbx & 4294967295
                                                                        rbx = rbx + rdx & 4294967295
                                                                        _v = rbx
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rcx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rcx = 5714178
                                                                        rax = rax + 5714178 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5714241:
                                                                        r15 = r15 - 664 & 4294967295
                                                                        rax = 1 + r14 & 4294967295
                                                                        rcx = rax ^ 2133983199
                                                                        rax = (rcx + ((rax & 4281466847) << 1)) * 9427 + 567197491 & 4294967295
                                                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                        rax = rax - rcx & 4294967295
                                                                        rcx = -(rax + rax & 101402) & 4294967295
                                                                        rax = rax + rcx + 1548011021 & 4294967295 ^ 1548011021
                                                                        rcx = 1096864
                                                                        rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                        rax = rax >> 14 & 65535 ^ 1829
                                                                        rcx = -(rax + rax & 42428) & 4294967295
                                                                        rax = rax + rcx + 336745182 & 4294967295 ^ 101983962
                                                                        rcx = -(rax + rax & 537225520) & 4294967295
                                                                        rax = rax + rcx + 1552594072 & 4294967295
                                                                        rcx = rax ^ 315158853
                                                                        f_212 = f_212 & 18446744069414584320 | rcx
                                                                        rcx = f_872
                                                                        rax = rax ^ 1317812040
                                                                        rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        f_212 = f_212 & 18446744069414584320 | rdi
                                                                        rdi = rdi ^ 1548011021
                                                                        rax = alloc(rdi)
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714430
                                                                            break
                                                                        f_3568 = rax
                                                                        rbx = r15
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5714430:
                                                                        f_3568 = rax
                                                                        rbx = r15
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                                            else:
                                                                if rip < 5714984:
                                                                    if rip == 5714663:
                                                                        r13 = r15
                                                                        steps += 1
                                                                        rip = 5714666
                                                                    elif rip == 5714856:
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5714928:
                                                                        r13 = r13 - 723 & 4294967295
                                                                        rax = rax & 4294967295 ^ 1944873911
                                                                        rcx = 1096864
                                                                        rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                        rax = rax >> 14 & 65535
                                                                        rcx = f_872
                                                                        rax = rax ^ 61681
                                                                        rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        rdi = rdi ^ 1548011021
                                                                        rax = alloc(rdi)
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714984
                                                                            break
                                                                        f_3768 = rax
                                                                        rbx = r13
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                                                else:
                                                                    if rip == 5714984:
                                                                        f_3768 = rax
                                                                        rbx = r13
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5715001:
                                                                        rax = r8 + r9 + 52476483 & 4294967295
                                                                        rcx = ((rax * 683988571 & 18446744073709551615) >> 45) * 51440 & 4294967295
                                                                        rax = rax - rcx & 4294967295
                                                                        r13 = r13 - 1010 & 4294967295
                                                                        rcx = -(rax + rax & 101402) & 4294967295
                                                                        rax = rax + rcx + 1548011021 & 4294967295 ^ 1548011021
                                                                        rcx = 1096864
                                                                        rax = (_ro0_u[rax] if rax < _ro0_n else rdmem((1096864 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                                        rax = rax >> 14 & 65535 ^ 28947
                                                                        rcx = -(rax + rax & 26614) & 4294967295
                                                                        rax = rax + rcx + 1748775931 & 4294967295 ^ 1748808217
                                                                        rcx = f_872
                                                                        rdi = (_ro1_u[(_ma - 0x148680) >> 2] if 0x148680 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x149800 and not (_ma & 3) else (_ro0_u[(_ma - 0x10BCA0) >> 2] if 0x10BCA0 <= _ma < 0x13E060 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        rdi = rdi ^ 1548011021
                                                                        rax = alloc(rdi)
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5715125
                                                                            break
                                                                        f_3520 = rax
                                                                        rbx = r13
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5715125:
                                                                        f_3520 = rax
                                                                        rbx = r13
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714828
                                                                            break
                                                                        rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011023 & 4294967295
                                                                        rax = 0
                                                                        rdx = 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5714856
                                                                            break
                                                                        if use_hooks and (rcx & 0xffffffff) == 0x5C444BC6:
                                                                            break
                                                                        _a = rcx & 4294967295
                                                                        cf = 1 if _a < 1547979718 else 0
                                                                        rax = rax & -256 | (1 if _a != 1547979718 else 0)
                                                                        rdx = rdx & -256 | (1 if _a == 1547979718 else 0)
                                                                        rsi = rdx * 665 & 4294967295
                                                                        r13 = rax * 639 + rbx + rsi & 4294967295
                                                                        rax = rbx + rdx + 660 & 4294967295
                                                                        _v = rax
                                                                        rax = (_v - 4294967296 if _v & 2147483648 else _v) & 18446744073709551615
                                                                        rdx = 1345152
                                                                        _v = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v & 18446744073709551615
                                                                        rdx = 5714828
                                                                        rax = rax + 5714828 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
    regs["rax"] = rax; regs["rbx"] = rbx; regs["rcx"] = rcx; regs["rdx"] = rdx
    regs["rsi"] = rsi; regs["rdi"] = rdi; regs["rbp"] = rbp; regs["rsp"] = rsp
    regs["r8"] = r8; regs["r9"] = r9; regs["r10"] = r10; regs["r11"] = r11
    regs["r12"] = r12; regs["r13"] = r13; regs["r14"] = r14; regs["r15"] = r15
    m.cf = cf
    frame[80] = f_80
    frame[212] = f_212
    frame[408] = f_408
    frame[872] = f_872
    frame[1352] = f_1352
    frame[3344] = f_3344
    frame[3368] = f_3368
    frame[3384] = f_3384
    frame[3416] = f_3416
    frame[3424] = f_3424
    frame[3448] = f_3448
    frame[3456] = f_3456
    frame[3504] = f_3504
    frame[3520] = f_3520
    frame[3560] = f_3560
    frame[3568] = f_3568
    frame[3656] = f_3656
    frame[3664] = f_3664
    frame[3672] = f_3672
    frame[3688] = f_3688
    frame[3696] = f_3696
    frame[3712] = f_3712
    frame[3744] = f_3744
    frame[3768] = f_3768
    frame[3824] = f_3824
    return rip, steps

def _make_block(bid):
    def _fn(m):
        rip, _ = run_vm(m, entry=bid, max_steps=1, use_hooks=False)
        return rip
    return _fn

for _bid in (5690172, 5690207, 5690431, 5690485, 5690541, 5690601, 5690658, 5690714, 5690777, 5690952, 5691012, 5691075, 5691133, 5691191, 5691250, 5691452, 5691515, 5691581, 5691645, 5691707, 5691723, 5691781, 5691844, 5691904, 5691966, 5692019, 5692024, 5692041, 5692107, 5692167, 5692225, 5692406, 5692461, 5692520, 5692582, 5692597, 5692660, 5692720, 5692775, 5692928, 5692941, 5693005, 5693063, 5693130, 5693298, 5693354, 5693415, 5693551, 5693607, 5693665, 5693769, 5693827, 5693885, 5694036, 5694101, 5694157, 5694284, 5694341, 5694404, 5694420, 5694481, 5694537, 5694733, 5694797, 5694857, 5694921, 5695058, 5695072, 5695134, 5695197, 5695262, 5695478, 5695539, 5695756, 5695811, 5695874, 5696012, 5696030, 5696087, 5696146, 5696392, 5696448, 5696505, 5696566, 5696571, 5696588, 5696649, 5696713, 5697026, 5697084, 5697154, 5697261, 5697325, 5697387, 5697583, 5697597, 5697662, 5697720, 5697781, 5697786, 5697805, 5697863, 5697921, 5698081, 5698143, 5698195, 5698346, 5698415, 5698470, 5698667, 5698678, 5698699, 5698752, 5698808, 5698906, 5698921, 5698978, 5699031, 5699224, 5699285, 5699345, 5699410, 5699582, 5699598, 5699658, 5699719, 5699780, 5699785, 5699804, 5699865, 5699926, 5700195, 5700255, 5700547, 5700562, 5700630, 5700786, 5700852, 5701117, 5701175, 5701238, 5701243, 5701261, 5701327, 5701467, 5701482, 5701548, 5701833, 5701847, 5702085, 5702150, 5702313, 5702380, 5702505, 5702521, 5702590, 5702682, 5702752, 5702812, 5702834, 5702901, 5702961, 5702966, 5702983, 5703046, 5703209, 5703283, 5703573, 5703627, 5703912, 5703972, 5704034, 5704039, 5704056, 5704112, 5704172, 5704177, 5704194, 5704253, 5704269, 5704329, 5704531, 5704588, 5704776, 5704840, 5704856, 5705542, 5705605, 5705664, 5705669, 5705686, 5705752, 5705891, 5705954, 5706016, 5706021, 5706040, 5706102, 5706117, 5706179, 5706240, 5706245, 5706263, 5706327, 5706340, 5706402, 5706418, 5706622, 5706681, 5706801, 5706816, 5706975, 5707182, 5707417, 5707478, 5707483, 5707502, 5707773, 5707934, 5707952, 5707968, 5708139, 5708397, 5708424, 5708440, 5708455, 5708609, 5708624, 5708685, 5708690, 5708708, 5708934, 5708948, 5709009, 5709014, 5709032, 5709338, 5709358, 5709525, 5709653, 5709659, 5709676, 5709692, 5709848, 5709957, 5710146, 5710362, 5710484, 5710498, 5710653, 5710812, 5710832, 5710991, 5711200, 5711353, 5711414, 5711419, 5711436, 5711716, 5711726, 5711740, 5712014, 5712027, 5712043, 5712251, 5712370, 5712432, 5712437, 5712456, 5712645, 5712850, 5713052, 5713111, 5713116, 5713135, 5713393, 5713571, 5713588, 5713649, 5713654, 5713671, 5713679, 5713827, 5713843, 5713987, 5714007, 5714161, 5714178, 5714241, 5714430, 5714446, 5714663, 5714666, 5714752, 5714809, 5714828, 5714856, 5714922, 5714928, 5714984, 5715001, 5715125):
    BLOCKS[_bid] = _make_block(_bid)

