"""Optimized pure-Python VM core (generated offline; stdlib only)."""
from __future__ import annotations

M32 = 0xFFFFFFFF
M64 = (1 << 64) - 1
BLOCKS = {}
_FRAME_OFFS = (80, 212, 408, 832, 1352, 3352, 3360, 3376, 3400, 3408, 3456, 3464, 3496, 3512, 3528, 3536, 3584, 3592, 3600, 3640, 3648, 3680, 3720, 3752)

def run_vm(m, entry=5666435, max_steps=10_000_000, use_hooks=True):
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
    f_832 = frame.get(832, 0)
    f_1352 = frame.get(1352, 0)
    f_3352 = frame.get(3352, 0)
    f_3360 = frame.get(3360, 0)
    f_3376 = frame.get(3376, 0)
    f_3400 = frame.get(3400, 0)
    f_3408 = frame.get(3408, 0)
    f_3456 = frame.get(3456, 0)
    f_3464 = frame.get(3464, 0)
    f_3496 = frame.get(3496, 0)
    f_3512 = frame.get(3512, 0)
    f_3528 = frame.get(3528, 0)
    f_3536 = frame.get(3536, 0)
    f_3584 = frame.get(3584, 0)
    f_3592 = frame.get(3592, 0)
    f_3600 = frame.get(3600, 0)
    f_3640 = frame.get(3640, 0)
    f_3648 = frame.get(3648, 0)
    f_3680 = frame.get(3680, 0)
    f_3720 = frame.get(3720, 0)
    f_3752 = frame.get(3752, 0)
    _ro0_u, _ro0_i, _ro0_n = m.ro_view(0x3670)
    _ro1_u, _ro1_i, _ro1_n = m.ro_view(0x148680)
    _roc_u, _roc_i, _roc_n = m.ro_view(0xC0000)
    rip = entry
    steps = 0
    while steps < max_steps:
        if rip == 5689503:
            steps += 1
            if steps >= max_steps:
                rip = 5666460
                break
            r15 = r15 - 3 & 4294967295
            r14 = r11 & 4294967295 ^ 1548011021
            r9 = r14 * 13000 & 4294967295
            rax = r9 ^ 2581589981
            r10 = r14 * 26000 & 4294967295
            rcx = r10 & 868212656
            rax = rax + rcx + 1807406315 & 4294967295
            rcx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
            rax = rax - rcx & 4294967295
            rcx = 13936
            rdx = (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4))
            rdx = rdx ^ r11 & 4294967295
            rax = rdx & 65535 ^ 36484
            rcx = -(rax + rax & 27514) & 4294967295
            rax = rax + rcx + 1629697469 & 4294967295 ^ 695286585
            rcx = -(rax + rax & 4425792) & 4294967295
            r8 = rax + rcx + 27378720 & 4294967295
            rdx = rdx >> 16 ^ 2608262377
            rax = 1 if rdx ^ 2147483648 > 460764487 else 0
            _a = rdx
            cf = 1 if _a < 2608248136 else 0
            rcx = 1 if _a ^ 2147483648 < 460764488 else 0
            rsi = rcx * 219 + (rax << 2) + r15 & 4294967295
            r15 = r15 + rcx & 4294967295
            rax = (r15 - 4294967296 if r15 & 2147483648 else r15) & 18446744073709551615
            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
            rax = _v1 & 18446744073709551615
            rcx = 5666606
            rax = rax + 5666606 & 18446744073709551615
            steps += 1
            rip = rax
        elif rip == 5667382:
            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764515 else 0
            _a = rdx & 4294967295
            cf = 1 if _a < 2608248164 else 0
            rcx = 1 if _a ^ 2147483648 < 460764516 else 0
            rbx = rcx * 124 + (rax << 1) + rsi & 4294967295
            rsi = rsi + rcx & 4294967295
            rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
            rax = _v1 & 18446744073709551615
            rcx = 5667382
            rax = rax + 5667382 & 18446744073709551615
            steps += 1
            rip = rax
        elif rip == 5689238:
            r8 = r8 & 4294967295 ^ 1240665234
            rcx = 1 if r8 > 1969 else 0
            _a = r8
            cf = 1 if _a < 1970 else 0
            rdx = 1 if _a < 1970 else 0
            rsi = rdx * 1092 & 4294967295
            r13 = rcx * 1090 + rsi + rbx & 4294967295
            rcx = rdx + rbx + 1085 & 4294967295
            rcx = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
            rdx = 1345152
            _v1 = (_ro1_i[rcx] if rcx < _ro1_n else ((_tmp := rdmem((1345152 + (rcx << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
            rcx = _v1 & 18446744073709551615
            rdx = 5689238
            rcx = rcx + 5689238 & 18446744073709551615
            steps += 1
            rip = rcx
        else:
            if rip < 5672294:
                if rip < 5668288:
                    if rip < 5667491:
                        if rip == 5666663:
                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764442 else 0
                            _a = rdx & 4294967295
                            cf = 1 if _a < 2608248091 else 0
                            rdi = 1 if _a ^ 2147483648 < 460764443 else 0
                            rbx = rdi * 111 & 4294967295
                            rcx = rax + (rax << 2) + rbx + rsi & 4294967295
                            rsi = rsi + rdi & 4294967295
                            rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                            rax = _v1 & 18446744073709551615
                            rsi = 5666663
                            rax = rax + 5666663 & 18446744073709551615
                            steps += 1
                            rip = rax
                        else:
                            if rip == 5666718:
                                rsi = 1 if rdx & 4294967295 ^ 2147483648 > 460764428 else 0
                                _a = rdx & 4294967295
                                cf = 1 if _a < 2608248077 else 0
                                rax = 1 if _a ^ 2147483648 < 460764429 else 0
                                rbx = rax + (rax + (rax << 3) << 2) & 4294967295
                                rsi = rsi + rsi & 4294967295
                                rbx = rbx - rsi + rcx & 4294967295
                                rcx = rcx + rax & 4294967295
                                rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                rax = _v1 & 18446744073709551615
                                rcx = 5666718
                                rax = rax + 5666718 & 18446744073709551615
                                steps += 1
                                rip = rax
                            else:
                                if rip == 5667435:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764501 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248150 else 0
                                    rcx = 1 if _a ^ 2147483648 < 460764502 else 0
                                    rsi = rcx * 53 & 4294967295
                                    rax = rax + rax & 4294967295
                                    rsi = rsi - rax + rbx & 4294967295
                                    rbx = rbx + rcx & 4294967295
                                    rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rcx = 5667435
                                    rax = rax + 5667435 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip == 5666776:
                                        rsi = 1 if rdx & 4294967295 ^ 2147483648 > 460764421 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248070 else 0
                                        rax = 1 if _a ^ 2147483648 < 460764422 else 0
                                        rcx = rax << 2
                                        rcx = rcx + (rcx << 2) & 4294967295
                                        rsi = (rsi + rsi & 4294967295 | rcx) + rbx & 4294967295
                                        rax = rax + rbx & 4294967295
                                        rax = rax - 4294967296 if rax & 2147483648 else rax
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5666776
                                        rax = rax + 5666776 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5666838:
                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764418 else 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248067 else 0
                                            rcx = 1 if _a ^ 2147483648 < 460764419 else 0
                                            rdi = rcx + (rcx << 2) & 4294967295
                                            rbx = rcx + (rdi << 1) & 4294967295
                                            rdi = rax + (rax << 2) + rbx + rsi & 4294967295
                                            rsi = rsi + rcx & 4294967295
                                            rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rcx = 5666838
                                            rax = rax + 5666838 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip < 5667011:
                                                if rip == 5666896:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764416 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248065 else 0
                                                    rsi = 1 if _a ^ 2147483648 < 460764417 else 0
                                                    rcx = (rsi << 3) - rsi & 4294967295
                                                    rax = rax + (rax << 1) & 4294967295
                                                    rcx = rcx + (rax << 2) + rdi & 4294967295
                                                    rdi = rdi + rsi & 4294967295
                                                    rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rsi = 5666896
                                                    rax = rax + 5666896 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5666958:
                                                        rax = 0
                                                        rsi = 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248064 else 0
                                                        rax = 1 if _a != 2608248064 else 0
                                                        rsi = 1 if _a == 2608248064 else 0
                                                        r15 = rax * 4294965850 - rsi + rcx & 4294967295
                                                        rcx = rcx + rsi & 4294967295
                                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5666958
                                                        rax = rax + 5666958 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    elif rip == 5666435:
                                                        rcx = f_832
                                                        _ma = 8760 + rcx & 18446744073709551615
                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                            vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                        else:
                                                            wrmem(_ma, 4, (rax & 0xffffffff))
                                                        r11 = 1548011011
                                                        r12 = 3597308191
                                                        steps += 1
                                                        rip = 5666460
                                                    elif rip == 5666460:
                                                        r15 = r15 - 3 & 4294967295
                                                        r14 = r11 & 4294967295 ^ 1548011021
                                                        r9 = r14 * 13000 & 4294967295
                                                        rax = r9 ^ 2581589981
                                                        r10 = r14 * 26000 & 4294967295
                                                        rcx = r10 & 868212656
                                                        rax = rax + rcx + 1807406315 & 4294967295
                                                        rcx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rax = rax - rcx & 4294967295
                                                        rcx = 13936
                                                        rdx = (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4))
                                                        rdx = rdx ^ r11 & 4294967295
                                                        rax = rdx & 65535 ^ 36484
                                                        rcx = -(rax + rax & 27514) & 4294967295
                                                        rax = rax + rcx + 1629697469 & 4294967295 ^ 695286585
                                                        rcx = -(rax + rax & 4425792) & 4294967295
                                                        r8 = rax + rcx + 27378720 & 4294967295
                                                        rdx = rdx >> 16 ^ 2608262377
                                                        rax = 1 if rdx ^ 2147483648 > 460764487 else 0
                                                        _a = rdx
                                                        cf = 1 if _a < 2608248136 else 0
                                                        rcx = 1 if _a ^ 2147483648 < 460764488 else 0
                                                        rsi = rcx * 219 + (rax << 2) + r15 & 4294967295
                                                        r15 = r15 + rcx & 4294967295
                                                        rax = (r15 - 4294967296 if r15 & 2147483648 else r15) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5666606
                                                        rax = rax + 5666606 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        raise KeyError(rip)
                                            else:
                                                if rip == 5667011:
                                                    rcx = -(r14 + r14 + 2 & 965888132) & 4294967295
                                                    rcx = rcx + r14 + 482944067 & 4294967295
                                                    r9 = r9 & 4294967295 ^ 3471773695
                                                    r10 = (r10 & 2648580080) + r9 & 4294967295
                                                    rdx = r10 + r10 + 1834471202 & 3096022032
                                                    r10 = r10 - rdx - 1829720674 & 4294967295
                                                    f_212 = f_212 & 18446744069414584320 | r10
                                                    rcx = rcx ^ 1170893803
                                                    r10 = r10 ^ 1548011021
                                                    rdx = ((r10 * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                    _v = rcx
                                                    rcx = (_v << 22 | _v >> 10) & 4294967295
                                                    r10 = r10 - rdx & 4294967295
                                                    rdx = -(rcx + rcx & 3096022042) & 4294967295
                                                    rsi = rcx + rdx + 1548011021 & 4294967295
                                                    rdi = rcx << 10 & 4294967295
                                                    rcx = rcx << 11 & 3096020992
                                                    rdi = rdi - rcx & 4294967295
                                                    rdx = f_832
                                                    r8 = r8 & 4294967295 ^ 1240665234
                                                    rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rdi = rdi + 1548011021 & 4294967295
                                                    rsi = rsi >> 22
                                                    rdi = (rdi ^ 1548011021 | rsi) ^ 369
                                                    rsi = -(rdi + rdi & 2332986140) + rdi & 4294967295
                                                    rsi = rsi + 1166493070 & 4294967295
                                                    rax = 13936
                                                    rsi = (rsi ^ (_ro0_u[r10] if r10 < _ro0_n else rdmem((13936 + (r10 << 2)) & 0xffffffffffffffff, 4)))
                                                    rax = rsi ^ 1166493070
                                                    f_212 = f_212 & 18446744069414584320 | rax
                                                    rsi = rsi >> 16 ^ 6506
                                                    rcx = rcx ^ 1548011021
                                                    r8 = f_80
                                                    rax = r8 + (rcx << 2) & 18446744073709551615
                                                    rdi = rax * 1991943767 & 4294967295
                                                    steps += 1
                                                    rip = 5667271
                                                elif rip == 5667271:
                                                    if use_hooks:
                                                        rk[rcx] = rdmem((rdx + (rsi << 2)) & 0xffffffffffffffff, 4)
                                                    rdi = ((rdi & 0xffffffff) ^ (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rsi << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                    rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := 7412368) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rsi = rdmem(7409768, 8)
                                                    rdx = rdx & 578459292
                                                    rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rsi + rdx) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rsi = rdx + rax + 578459294 & 4294967295
                                                    rax = rax + rdx + 578459296 & 4294967295
                                                    rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := 7409832) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rbx = 2453762273
                                                    rdx = rdx ^ 2453762273
                                                    rsi = rsi & rdx
                                                    rax = rax & rdx
                                                    rdx = rdmem(7412376, 8)
                                                    rbx = 8101686539900007000
                                                    rdx = rdx ^ 8101686539900007000
                                                    rdi = (rdi ^ (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + rsi) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                    rdi = (rdi ^ (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + rax) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                    rdi = rdi ^ 142931652
                                                    _ma = r8 + (rcx << 2) & 18446744073709551615
                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                        vreg[(_ma - 1075838976) >> 2] = rdi
                                                    else:
                                                        wrmem(_ma, 4, rdi)
                                                    r15 = r15 - 1445 & 4294967295
                                                    r13 = r15
                                                    steps += 1
                                                    if use_hooks and len(rk) >= 88:
                                                        rip = 5689406
                                                        break
                                                    rip = 5689406
                                                else:
                                                    raise KeyError(rip)
                    else:
                        if rip == 5668232:
                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764529 else 0
                            _a = rdx & 4294967295
                            cf = 1 if _a < 2608248178 else 0
                            rsi = 1 if _a ^ 2147483648 < 460764530 else 0
                            rcx = rsi * 83 + (rax << 3) + rbx & 4294967295
                            rbx = rbx + rsi & 4294967295
                            rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                            rax = _v1 & 18446744073709551615
                            rsi = 5668232
                            rax = rax + 5668232 & 18446744073709551615
                            steps += 1
                            rip = rax
                        else:
                            if rip < 5667861:
                                if rip == 5667491:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764494 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248143 else 0
                                    rcx = 1 if _a ^ 2147483648 < 460764495 else 0
                                    rdi = rcx + (rcx + (rcx << 3) << 1) & 4294967295
                                    rax = rax + (rax << 1) & 4294967295
                                    rdi = rdi - rax + rsi & 4294967295
                                    rsi = rsi + rcx & 4294967295
                                    rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rcx = 5667491
                                    rax = rax + 5667491 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip == 5667550:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764490 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248139 else 0
                                        rcx = 1 if _a ^ 2147483648 < 460764491 else 0
                                        rsi = rcx << 4 & 4294967295 | rcx
                                        rbx = rax + (rax << 2) + rsi + rdi & 4294967295
                                        rdi = rdi + rcx & 4294967295
                                        rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5667550
                                        rax = rax + 5667550 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    elif rip == 5667610:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764488 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248137 else 0
                                        rcx = 1 if _a ^ 2147483648 < 460764489 else 0
                                        rsi = rcx + rcx & 4294967295
                                        rdi = rsi + (rsi << 1) & 4294967295
                                        rax = rax + (rax << 1) & 4294967295
                                        rdi = rdi - rax + rbx & 4294967295
                                        rcx = rcx + rbx & 4294967295
                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5667610
                                        rax = rax + 5667610 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    elif rip == 5667670:
                                        rdi = rdi - 1264 & 4294967295
                                        rax = -(r14 + r14 + 2 & 935739828) & 4294967295
                                        rax = rax + r14 + 467869915 & 4294967295
                                        rcx = 7234 + r14 & 4294967295
                                        rdx = rcx ^ 3757896293
                                        rcx = rdx + ((rcx & 3757896293) << 1) & 4294967295
                                        rdx = rcx * 13000 & 4294967295
                                        rcx = rcx * 26000 + 907398704 & 3096022032
                                        rdx = rdx - rcx - 145773275 & 4294967295 ^ 1548011021
                                        rcx = ((rdx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                        rdx = rdx - rcx & 4294967295
                                        rcx = 13936
                                        rax = (rax ^ (_ro0_u[rdx] if rdx < _ro0_n else rdmem((13936 + (rdx << 2)) & 0xffffffffffffffff, 4)))
                                        rax = rax >> 16
                                        rcx = rax ^ 1548015616
                                        f_212 = f_212 & 18446744069414584320 | rcx
                                        rcx = f_832
                                        rax = rax ^ 7693
                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                        rax = rax ^ 1548011021
                                        rcx = f_408
                                        rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + rax) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                        rcx = -(rax + rax & 26) & 4294967295
                                        rax = rax + rcx + 1548011021 & 4294967295
                                        rbx = rdi
                                        steps += 1
                                        rip = 5689238
                                    else:
                                        raise KeyError(rip)
                            else:
                                if rip == 5667861:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764458 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248107 else 0
                                    rdi = 1 if _a ^ 2147483648 < 460764459 else 0
                                    rsi = rdi * 55 & 4294967295
                                    rax = rax + (rax << 1) & 4294967295
                                    rsi = rsi - rax + rcx & 4294967295
                                    rcx = rcx + rdi & 4294967295
                                    rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rcx = 5667861
                                    rax = rax + 5667861 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip == 5667917:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764451 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248100 else 0
                                        rdi = 1 if _a ^ 2147483648 < 460764452 else 0
                                        rcx = rdi + (rdi << 2) & 4294967295
                                        rcx = rcx + (rcx << 1) + (rax << 1) + rsi & 4294967295
                                        rsi = rsi + rdi & 4294967295
                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rsi = 5667917
                                        rax = rax + 5667917 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    elif rip == 5667975:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764445 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248094 else 0
                                        rdi = 1 if _a ^ 2147483648 < 460764446 else 0
                                        rsi = rdi + (rdi << 2) & 4294967295
                                        rbx = rdi + (rsi << 2) & 4294967295
                                        rsi = rax + (rax + (rax << 1) << 2) & 4294967295
                                        rsi = rsi + rbx + rcx & 4294967295
                                        rcx = rcx + rdi & 4294967295
                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5667975
                                        rax = rax + 5667975 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    elif rip == 5668037:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764443 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248092 else 0
                                        rcx = 1 if _a ^ 2147483648 < 460764444 else 0
                                        rdi = rcx + (rcx << 1) & 4294967295
                                        rax = rax << 2 & 4294967295
                                        rbx = rax + (rdi << 2) + rsi & 4294967295
                                        rsi = rsi + rcx & 4294967295
                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5668037
                                        rax = rax + 5668037 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        raise KeyError(rip)
                else:
                    if rip < 5669290:
                        if rip == 5668288:
                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764522 else 0
                            _a = rdx & 4294967295
                            cf = 1 if _a < 2608248171 else 0
                            rdi = 1 if _a ^ 2147483648 < 460764523 else 0
                            rsi = rdi << 2
                            rsi = rsi + (rsi << 2) & 4294967295
                            rax = rax << 2 & 4294967295
                            rsi = rsi - rax + rcx & 4294967295
                            rdi = rdi + rcx & 4294967295
                            rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                            rax = _v1 & 18446744073709551615
                            rcx = 5668288
                            rax = rax + 5668288 & 18446744073709551615
                            steps += 1
                            rip = rax
                        else:
                            if rip == 5668352:
                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764518 else 0
                                _a = rdx & 4294967295
                                cf = 1 if _a < 2608248167 else 0
                                rdi = 1 if _a ^ 2147483648 < 460764519 else 0
                                rcx = rdi + (rdi + (rdi << 1) << 2) & 4294967295
                                rcx = rcx + (rax << 2) + rsi & 4294967295
                                rsi = rsi + rdi & 4294967295
                                rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                rax = _v1 & 18446744073709551615
                                rsi = 5668352
                                rax = rax + 5668352 & 18446744073709551615
                                steps += 1
                                rip = rax
                            else:
                                if rip < 5668738:
                                    if rip == 5668617:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764435 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248084 else 0
                                        rcx = 1 if _a ^ 2147483648 < 460764436 else 0
                                        rsi = rcx + (rcx << 3) & 4294967295
                                        rsi = rsi + (rsi << 1) + rcx & 4294967295
                                        rax = rax + (rax << 2) & 4294967295
                                        rsi = rsi - rax + rbx & 4294967295
                                        rbx = rbx + rcx & 4294967295
                                        rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5668617
                                        rax = rax + 5668617 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    elif rip == 5668678:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764431 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248080 else 0
                                        rcx = 1 if _a ^ 2147483648 < 460764432 else 0
                                        rbx = (rcx << 3) - rcx & 4294967295
                                        rax = rax + rax & 4294967295
                                        rbx = rbx - rax + rsi & 4294967295
                                        rsi = rsi + rcx & 4294967295
                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5668678
                                        rax = rax + 5668678 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    elif rip == 5668409:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764516 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248165 else 0
                                        rsi = 1 if _a ^ 2147483648 < 460764517 else 0
                                        rdi = rsi + rsi & 4294967295
                                        rbx = rdi + (rdi << 2) & 4294967295
                                        rax = rax + (rax << 1) & 4294967295
                                        rbx = rbx - rax + rcx & 4294967295
                                        rsi = rsi + rcx & 4294967295
                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5668409
                                        rax = rax + 5668409 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        raise KeyError(rip)
                                else:
                                    if rip == 5668960:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764508 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248157 else 0
                                        rcx = 1 if _a ^ 2147483648 < 460764509 else 0
                                        rbx = rcx + (rcx << 3) & 4294967295
                                        rdi = rcx + (rbx << 1) & 4294967295
                                        rbx = (rax << 3) - rax + rdi + rsi & 4294967295
                                        rsi = rsi + rcx & 4294967295
                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5668960
                                        rax = rax + 5668960 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5668738:
                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764429 else 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248078 else 0
                                            rcx = 1 if _a ^ 2147483648 < 460764430 else 0
                                            rsi = rcx + rcx & 4294967295
                                            rsi = rsi + (rsi << 2) & 4294967295
                                            rax = rax + (rax << 1) & 4294967295
                                            rsi = rsi - rax + rbx & 4294967295
                                            rcx = rcx + rbx & 4294967295
                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rcx = 5668738
                                            rax = rax + 5668738 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip == 5669023:
                                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764504 else 0
                                                _a = rdx & 4294967295
                                                cf = 1 if _a < 2608248153 else 0
                                                rsi = 1 if _a ^ 2147483648 < 460764505 else 0
                                                rcx = rsi + (rsi + (rsi << 3) << 1) & 4294967295
                                                rax = rax + (rax << 1) & 4294967295
                                                rcx = rcx + (rax << 2) + rbx & 4294967295
                                                rbx = rbx + rsi & 4294967295
                                                rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                rax = _v1 & 18446744073709551615
                                                rsi = 5669023
                                                rax = rax + 5669023 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5669083:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764502 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248151 else 0
                                                    rsi = 1 if _a ^ 2147483648 < 460764503 else 0
                                                    rdi = rsi + (rsi << 3) & 4294967295
                                                    rbx = r13
                                                    r13 = (rax << 3) - rax + rdi + rcx & 4294967295
                                                    rcx = rcx + rsi & 4294967295
                                                    rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rbx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rcx = 5669083
                                                    rax = rax + 5669083 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                elif rip == 5668796:
                                                    rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                    rax = rax + r14 + 1548011022 & 4294967295
                                                    rcx = -(r14 + r14 + 14468 & 3096022042) & 4294967295
                                                    rcx = rcx + r14 + 1548018255 & 4294967295 ^ 1548011021
                                                    rdx = rcx * 13000 & 4294967295
                                                    rcx = rcx * 26000 & 3096022032
                                                    rdx = rdx - rcx + 1548011021 & 4294967295 ^ 1548011021
                                                    rcx = ((rdx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                    rdx = rdx - rcx & 4294967295
                                                    rcx = 13936
                                                    rax = (rax ^ (_ro0_u[rdx] if rdx < _ro0_n else rdmem((13936 + (rdx << 2)) & 0xffffffffffffffff, 4)))
                                                    rsi = rsi - 1414 & 4294967295
                                                    rax = rax >> 16
                                                    rcx = f_832
                                                    rax = rax ^ 22954
                                                    rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rcx = f_3648
                                                    rax = rax ^ 1548011021
                                                    rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rbx = rsi
                                                    steps += 1
                                                    rip = 5689238
                                                elif rip == 5669152:
                                                    r13 = r13 - 1214 & 4294967295
                                                    rax = -(r14 + r14 + 2 & 1432434292) & 4294967295
                                                    rax = rax + r14 + 716217147 & 4294967295
                                                    rcx = 7234 + r14 & 4294967295
                                                    rdx = rcx ^ 1610248148
                                                    rcx = (rdx + ((rcx & 3757731796) << 1)) * 13000 + 444676704 & 4294967295
                                                    rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                    rcx = rcx - rdx & 4294967295
                                                    rdx = f_832
                                                    r8 = r8 & 4294967295 ^ 1240665234
                                                    rsi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rdi = 13936
                                                    rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                    rax = rax >> 16 ^ 12126
                                                    rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rcx = f_3352
                                                    steps += 1
                                                    if steps >= max_steps:
                                                        rip = 5687883
                                                        break
                                                    rsi = rsi ^ 1548011021
                                                    _ma = rcx + (rsi << 2) & 18446744073709551615
                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                        vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                    else:
                                                        wrmem(_ma, 4, (rax & 0xffffffff))
                                                    steps += 1
                                                    rip = 5689406
                                                else:
                                                    raise KeyError(rip)
                    else:
                        if rip < 5670030:
                            if rip < 5669757:
                                if rip == 5669697:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764536 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248185 else 0
                                    rdi = 1 if _a ^ 2147483648 < 460764537 else 0
                                    rsi = rdi * 39 & 4294967295
                                    rax = rax + rax & 4294967295
                                    rax = rax + (rax << 1) & 4294967295
                                    rsi = rsi - rax + rcx & 4294967295
                                    rcx = rcx + rdi & 4294967295
                                    rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rcx = 5669697
                                    rax = rax + 5669697 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip == 5669290:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764479 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248128 else 0
                                        rbx = 1 if _a ^ 2147483648 < 460764480 else 0
                                        rcx = rbx << 5 & 4294967295 | rbx
                                        rdi = rax + (rax << 2) + rcx + rsi & 4294967295
                                        rsi = rsi + rbx & 4294967295
                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5669290
                                        rax = rax + 5669290 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5669349:
                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764462 else 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248111 else 0
                                            rcx = 1 if _a ^ 2147483648 < 460764463 else 0
                                            rsi = rcx + (rcx << 2) & 4294967295
                                            rsi = rsi + (rsi << 1) & 4294967295
                                            rax = rax << 2 & 4294967295
                                            rsi = rsi - rax + rdi & 4294967295
                                            rdi = rdi + rcx & 4294967295
                                            rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rcx = 5669349
                                            rax = rax + 5669349 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip == 5669409:
                                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764460 else 0
                                                _a = rdx & 4294967295
                                                cf = 1 if _a < 2608248109 else 0
                                                rcx = 1 if _a ^ 2147483648 < 460764461 else 0
                                                rdi = (rcx << 3) - rcx & 4294967295
                                                rax = rax + rax & 4294967295
                                                rdi = rdi - rax + rsi & 4294967295
                                                rsi = rsi + rcx & 4294967295
                                                rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                rax = _v1 & 18446744073709551615
                                                rcx = 5669409
                                                rax = rax + 5669409 & 18446744073709551615
                                                rbx = r13
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5669473:
                                                    rax = 0
                                                    rcx = 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248107 else 0
                                                    rax = 1 if _a != 2608248107 else 0
                                                    rcx = 1 if _a == 2608248107 else 0
                                                    rsi = rcx + (rcx << 3) & 4294967295
                                                    r15 = rax * 4294965979 + rsi + rdi & 4294967295
                                                    rdi = rdi + rcx & 4294967295
                                                    rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rbx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rcx = 5669473
                                                    rax = rax + 5669473 & 18446744073709551615
                                                    r13 = rbx & 4294967295
                                                    steps += 1
                                                    rip = rax
                                                elif rip == 5669531:
                                                    r15 = r15 - 1326 & 4294967295
                                                    rax = -(r14 + r14 + 2 & 2162013612) & 4294967295
                                                    rcx = r14 + rax + 1081006807 & 4294967295
                                                    r9 = r9 & 4294967295 ^ 939458395
                                                    r10 = r10 & 1878916784
                                                    rax = r10 + r9 - 845416395 & 4294967295
                                                    rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                    rax = rax - rdx & 4294967295
                                                    rdx = -(rax + rax & 101402) & 4294967295
                                                    rax = rax + rdx + 1548011021 & 4294967295
                                                    f_212 = f_212 & 18446744069414584320 | rax
                                                    rax = rax ^ 1548011021
                                                    rdx = 13936
                                                    rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                    rcx = rcx >> 16
                                                    rax = f_832
                                                    rcx = rcx ^ 17792
                                                    rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    f_212 = f_212 & 18446744069414584320 | rdi
                                                    rdi = rdi ^ 1548011021
                                                    rsp = rsp - 8 & 18446744073709551615
                                                    wrmem(rsp, 8, 5669680)
                                                    rax = alloc(rdi)
                                                    steps += 1
                                                    if steps >= max_steps:
                                                        rip = 5669680
                                                        break
                                                    f_3496 = rax
                                                    r13 = r15
                                                    steps += 1
                                                    rip = 5689406
                                                elif rip == 5669680:
                                                    f_3496 = rax
                                                    r13 = r15
                                                    steps += 1
                                                    rip = 5689406
                                                else:
                                                    raise KeyError(rip)
                            else:
                                if rip == 5669757:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764532 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248181 else 0
                                    rcx = 1 if _a ^ 2147483648 < 460764533 else 0
                                    rdi = rcx + (rcx << 2) & 4294967295
                                    rbx = rdi + (rdi << 2) + rcx & 4294967295
                                    rdi = (rax << 4 & 4294967295 | rax) + rbx + rsi & 4294967295
                                    rsi = rsi + rcx & 4294967295
                                    rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rcx = 5669757
                                    rax = rax + 5669757 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                elif rip == 5669976:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764424 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248073 else 0
                                    rdi = 1 if _a ^ 2147483648 < 460764425 else 0
                                    rax = rax + rax & 4294967295
                                    rcx = rax + (rdi << 3) + rsi & 4294967295
                                    rsi = rsi + rdi & 4294967295
                                    rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rsi = 5669976
                                    rax = rax + 5669976 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                elif rip == 5669823:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764530 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248179 else 0
                                    rcx = 1 if _a ^ 2147483648 < 460764531 else 0
                                    rsi = rax << 3
                                    rax = rax - rsi & 4294967295
                                    rsi = r13
                                    r13 = rax + (rcx << 3) + rdi & 4294967295
                                    rdi = rdi + rcx & 4294967295
                                    rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rsi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rcx = 5669823
                                    rax = rax + 5669823 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    raise KeyError(rip)
                        else:
                            if rip < 5671334:
                                if rip == 5670030:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764422 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248071 else 0
                                    rsi = 1 if _a ^ 2147483648 < 460764423 else 0
                                    rdi = rsi * 4294965878 & 4294967295
                                    rbx = (rax << 3) - rax + rdi + rcx & 4294967295
                                    rcx = rcx + rsi & 4294967295
                                    rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rcx = 5670030
                                    rax = rax + 5670030 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip == 5670112:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764497 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248146 else 0
                                        rcx = 1 if _a ^ 2147483648 < 460764498 else 0
                                        rsi = rcx + rcx & 4294967295
                                        rsi = rsi + (rsi << 3) & 4294967295
                                        rax = rax + rax & 4294967295
                                        rsi = rsi - rax + rdi & 4294967295
                                        rcx = rcx + rdi & 4294967295
                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5670112
                                        rax = rax + 5670112 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5671016:
                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764438 else 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248087 else 0
                                            rdi = 1 if _a ^ 2147483648 < 460764439 else 0
                                            rcx = rdi + (rdi << 2) & 4294967295
                                            rbx = rdi + (rcx << 2) + rdi & 4294967295
                                            rax = rax + (rax << 2) & 4294967295
                                            rcx = rax + (rax << 1) + rbx + rsi & 4294967295
                                            rsi = rsi + rdi & 4294967295
                                            rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rsi = 5671016
                                            rax = rax + 5671016 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip < 5670636:
                                                if rip == 5670394:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764454 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248103 else 0
                                                    rdi = 1 if _a ^ 2147483648 < 460764455 else 0
                                                    rsi = (rdi << 4) + (rax << 1) + rcx & 4294967295
                                                    rcx = rcx + rdi & 4294967295
                                                    rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rcx = 5670394
                                                    rax = rax + 5670394 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5670170:
                                                        rbx = 1 if rdx & 4294967295 ^ 2147483648 > 460764495 else 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248144 else 0
                                                        rax = 1 if _a ^ 2147483648 < 460764496 else 0
                                                        rbx = rbx + rbx - rax + rsi & 4294967295
                                                        rsi = rsi + rax & 4294967295
                                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5670170
                                                        rax = rax + 5670170 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5670450:
                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764452 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248101 else 0
                                                            rcx = 1 if _a ^ 2147483648 < 460764453 else 0
                                                            rdi = rcx + (rcx << 2) & 4294967295
                                                            rbx = r13
                                                            r13 = rax + (rax << 1) + rdi + rsi & 4294967295
                                                            rsi = rsi + rcx & 4294967295
                                                            rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rbx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5670450
                                                            rax = rax + 5670450 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            if rip == 5670222:
                                                                rbx = rbx - 1236 & 4294967295
                                                                rax = 1 + r14 & 4294967295
                                                                rcx = rax ^ 2041
                                                                rax = rcx + ((rax & 1017) << 1) + 7 & 1024
                                                                rcx = rax + rax & 4294967295
                                                                rdx = 1 if rax == rcx else 0
                                                                rdx = rdx << 11 & 4294967295
                                                                rcx = rdx + r14 - 1023 & 4294967295
                                                                rdx = rdx + r14 & 4294967295
                                                                rax = rdx + rdx - 2046 & 3096022042
                                                                rcx = rcx - rax + 1548011021 & 4294967295
                                                                r9 = r9 & 4294967295 ^ 3688326591
                                                                r10 = r10 & 3081685872
                                                                rax = r10 + r9 + 700682705 & 4294967295
                                                                rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                rax = rax - rdx & 4294967295
                                                                rdx = 13936
                                                                rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                                rcx = rcx >> 16
                                                                rax = f_832
                                                                rcx = rcx ^ 22954
                                                                rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                f_212 = f_212 & 18446744069414584320 | rax
                                                                rcx = f_3496
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5688323
                                                                    break
                                                                rax = rax ^ 1548011021
                                                                rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                steps += 1
                                                                rip = 5689238
                                                            else:
                                                                if rip == 5670097:
                                                                    cf = 1 if f_3376 & 4294967295 < 1 else 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5689230
                                                                        break
                                                                    rax = 1548011021
                                                                    rax = 1548011021 - cf & 4294967295
                                                                    steps += 1
                                                                    rip = 5689238
                                                                elif rip == 5670509:
                                                                    r13 = r13 - 1343 & 4294967295
                                                                    r9 = r9 & 4294967295 ^ 1031523294
                                                                    r10 = r10 & 2063046576
                                                                    rax = -(r14 + r14 + 2 & 5794482) & 4294967295
                                                                    rax = rax + r14 + 2897242 & 4294967295
                                                                    rcx = r10 + r9 - 937481294 & 4294967295
                                                                    rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                    rcx = rcx - rdx & 4294967295
                                                                    rdx = 13936
                                                                    rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                                    rax = rax >> 16
                                                                    rcx = f_832
                                                                    rax = rax ^ 1474
                                                                    rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                    rdi = rdi ^ 1548011021
                                                                    rsp = rsp - 8 & 18446744073709551615
                                                                    wrmem(rsp, 8, 5670621)
                                                                    rax = alloc(rdi)
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5670621
                                                                        break
                                                                    f_3648 = rax
                                                                    steps += 1
                                                                    rip = 5689406
                                                                elif rip == 5670621:
                                                                    f_3648 = rax
                                                                    steps += 1
                                                                    rip = 5689406
                                                                else:
                                                                    raise KeyError(rip)
                                            else:
                                                if rip == 5670636:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764525 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248174 else 0
                                                    rcx = 1 if _a ^ 2147483648 < 460764526 else 0
                                                    rdi = rcx + rcx & 4294967295
                                                    rbx = rdi + (rdi << 3) & 4294967295
                                                    rax = rax + (rax << 1) & 4294967295
                                                    rbx = rbx - rax + rsi & 4294967295
                                                    rcx = rcx + rsi & 4294967295
                                                    rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rcx = 5670636
                                                    rax = rax + 5670636 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5670695:
                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764523 else 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248172 else 0
                                                        rcx = 1 if _a ^ 2147483648 < 460764524 else 0
                                                        rdi = rcx + rcx & 4294967295
                                                        rax = rax + (rax << 1) & 4294967295
                                                        rdi = rdi - rax + rbx & 4294967295
                                                        rcx = rcx + rbx & 4294967295
                                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5670695
                                                        rax = rax + 5670695 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5671081:
                                                            rsi = 1 if rdx & 4294967295 ^ 2147483648 > 460764436 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248085 else 0
                                                            rdi = 1 if _a ^ 2147483648 < 460764437 else 0
                                                            rsi = rsi + (rsi << 1) + rdi & 4294967295
                                                            rax = r13
                                                            r13 = rcx - rsi & 4294967295
                                                            rcx = rcx + rdi & 4294967295
                                                            rcx = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rcx = _v1 & 18446744073709551615
                                                            rax = 5671081
                                                            rcx = rcx + 5671081 & 18446744073709551615
                                                            steps += 1
                                                            rip = rcx
                                                        else:
                                                            if rip == 5670751:
                                                                r11 = f_832 & 4294967295
                                                                r8 = r8 & 4294967295 ^ 1240665234
                                                                r15 = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r11 + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                r9 = r9 & 4294967295 ^ 1609432925
                                                                r10 = (r10 & 3218865840) + r9 & 4294967295
                                                                rax = r10 + r10 + 1264185446 & 3096022032
                                                                r10 = r10 - rax + 32620096 & 4294967295
                                                                rax = -(r14 + r14 + 2 & 704278716) & 4294967295
                                                                rcx = r14 + rax + 352139359 & 4294967295
                                                                r10 = r10 ^ 1548011021
                                                                rax = ((r10 * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                r10 = r10 - rax & 4294967295
                                                                rax = 13936
                                                                rcx = (rcx ^ (_ro0_u[r10] if r10 < _ro0_n else rdmem((13936 + (r10 << 2)) & 0xffffffffffffffff, 4)))
                                                                r8 = f_3456
                                                                r15 = r15 ^ 1548011021
                                                                rsi = r8 + r15 & 18446744073709551615
                                                                rbx = rsi & 4294967295
                                                                rax = rsi << 5 & 4294967295
                                                                rbx = rbx - rax & 4294967295
                                                                rcx = rcx >> 16 ^ 4371
                                                                rbx = ((rbx & -0x100) | ((rbx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((r11 + (rcx << 2)) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                                rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := 7412368) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                rcx = rdmem(7409768, 8)
                                                                rax = rax & 254629208
                                                                rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + rax) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                rcx = rax + rsi + 254629210 & 4294967295
                                                                rax = rax + rsi + 254629212 & 4294967295
                                                                rsi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := 7409832) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                rdx = 2453762273
                                                                rsi = rsi ^ 2453762273
                                                                rcx = rcx & rsi
                                                                rax = rax & rsi
                                                                rsi = rdmem(7412376, 8)
                                                                rdx = 8101686539900007000
                                                                rsi = rsi ^ 8101686539900007000
                                                                rbx = ((rbx & -0x100) | ((rbx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rsi + rcx) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                                rbx = ((rbx & -0x100) | ((rbx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rsi + rax) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                                rbx = rbx & -256 | rbx & 255 ^ 182
                                                                wrmem(((r8 + r15) & 0xffffffffffffffff), 1, (rbx & 0xff))
                                                                rdi = rdi - 1146 & 4294967295
                                                                r13 = rdi
                                                                steps += 1
                                                                rip = 5689406
                                                            elif rip == 5671142:
                                                                r13 = r13 - 1385 & 4294967295
                                                                rax = -(r14 + r14 + 2 & 2312977378) & 4294967295
                                                                rcx = r14 + rax + 1156488690 & 4294967295
                                                                r9 = r9 & 4294967295 ^ 2130046911
                                                                r10 = r10 & 4260093808
                                                                rdx = r9 + r10 & 4294967295
                                                                rax = rdx + rdx + 222957474 & 3096022032
                                                                rdx = rdx - rax - 487993890 & 4294967295
                                                                rax = r9 + r10 - 2036044034 & 4294967295
                                                                rsi = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                rax = rax - rsi & 4294967295
                                                                rsi = -(rax + rax & 101402) & 4294967295
                                                                rax = rax + rsi + 1548011021 & 4294967295
                                                                rsi = rdx ^ 1548011021
                                                                rax = rdx if rsi < 39123 else rax
                                                                rax = rax ^ 1548011021
                                                                rdx = 13936
                                                                rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                                rcx = rcx >> 16 ^ 16640
                                                                rax = f_832
                                                                rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                rdi = rdi ^ 1548011021
                                                                rsp = rsp - 8 & 18446744073709551615
                                                                wrmem(rsp, 8, 5671321)
                                                                rax = alloc(rdi)
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5671321
                                                                    break
                                                                f_3640 = rax
                                                                steps += 1
                                                                rip = 5689406
                                                            elif rip == 5671321:
                                                                f_3640 = rax
                                                                steps += 1
                                                                rip = 5689406
                                                            else:
                                                                raise KeyError(rip)
                            else:
                                if rip < 5671607:
                                    if rip == 5671334:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764511 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248160 else 0
                                        rsi = 1 if _a ^ 2147483648 < 460764512 else 0
                                        rcx = (rsi << 3) - rsi + (rax << 1) + rbx & 4294967295
                                        rbx = rbx + rsi & 4294967295
                                        rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rsi = 5671334
                                        rax = rax + 5671334 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    elif rip == 5671542:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764483 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248132 else 0
                                        rbx = 1 if _a ^ 2147483648 < 460764484 else 0
                                        rcx = rbx << 4 & 4294967295
                                        rsi = ((rax << 3) - rax & 4294967295 | rcx) + rdi & 4294967295
                                        rdi = rdi + rbx & 4294967295
                                        rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5671542
                                        rax = rax + 5671542 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    elif rip == 5671394:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764509 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248158 else 0
                                        rsi = 1 if _a ^ 2147483648 < 460764510 else 0
                                        rdi = rsi + (rsi << 1) & 4294967295
                                        rax = rax << 3 & 4294967295
                                        r11 = r13
                                        r13 = rax + (rdi << 2) + rcx & 4294967295
                                        rcx = rcx + rsi & 4294967295
                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r11 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5671394
                                        rax = rax + 5671394 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        raise KeyError(rip)
                                else:
                                    if rip == 5671607:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764480 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248129 else 0
                                        rcx = 1 if _a ^ 2147483648 < 460764481 else 0
                                        rdi = rcx + (rcx << 2) & 4294967295
                                        rax = rax << 2 & 4294967295
                                        r11 = r13
                                        r13 = rax + (rdi << 1) + rsi & 4294967295
                                        rsi = rsi + rcx & 4294967295
                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r11 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5671607
                                        rax = rax + 5671607 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5672237:
                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764447 else 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248096 else 0
                                            rdi = 1 if _a ^ 2147483648 < 460764448 else 0
                                            rcx = rdi + (rdi << 2) & 4294967295
                                            rax = rax << 2 & 4294967295
                                            rcx = rax + (rcx << 1) + rsi & 4294967295
                                            rsi = rsi + rdi & 4294967295
                                            rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rsi = 5672237
                                            rax = rax + 5672237 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip == 5672042:
                                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764492 else 0
                                                _a = rdx & 4294967295
                                                cf = 1 if _a < 2608248141 else 0
                                                rcx = 1 if _a ^ 2147483648 < 460764493 else 0
                                                rsi = rcx + rcx & 4294967295
                                                rax = rax + (rax << 1) & 4294967295
                                                rsi = rsi - rax + rbx & 4294967295
                                                rcx = rcx + rbx & 4294967295
                                                rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                rax = _v1 & 18446744073709551615
                                                rcx = 5672042
                                                rax = rax + 5672042 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5672099:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764491 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248140 else 0
                                                    rcx = 1 if _a ^ 2147483648 < 460764492 else 0
                                                    rdx = rcx + (rcx << 2) & 4294967295
                                                    rbx = rax + (rax << 3) + rdx + rsi & 4294967295
                                                    rsi = rsi + rcx & 4294967295
                                                    rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rcx = 5672099
                                                    rax = rax + 5672099 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5671759:
                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764539 else 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248188 else 0
                                                        rdi = 1 if _a ^ 2147483648 < 460764540 else 0
                                                        rcx = rdi * 50 + (rax << 1) + rsi & 4294967295
                                                        rsi = rsi + rdi & 4294967295
                                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rsi = 5671759
                                                        rax = rax + 5671759 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5671888:
                                                            rcx = 1 if rdx & 4294967295 ^ 2147483648 > 460764419 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248068 else 0
                                                            rsi = 1 if _a ^ 2147483648 < 460764420 else 0
                                                            rbx = rsi << 3
                                                            r11 = r13
                                                            r13 = (rcx + (rcx << 1) & 4294967295 | rbx) + rdi & 4294967295
                                                            rsi = rsi + rdi & 4294967295
                                                            rcx = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r11 + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rcx = _v1 & 18446744073709551615
                                                            rax = 5671888
                                                            rcx = rcx + 5671888 & 18446744073709551615
                                                            steps += 1
                                                            rip = rcx
                                                        elif rip == 5671813:
                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764537 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248186 else 0
                                                            rsi = 1 if _a ^ 2147483648 < 460764538 else 0
                                                            rdi = rsi * 4294966197 & 4294967295
                                                            rbx = rdi + (rax << 1) + rcx & 4294967295
                                                            rcx = rcx + rsi & 4294967295
                                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5671813
                                                            rax = rax + 5671813 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5671872:
                                                            cf = 1 if f_3640 & 4294967295 < 1 else 0
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5689230
                                                                break
                                                            rax = 1548011021
                                                            rax = 1548011021 - cf & 4294967295
                                                            steps += 1
                                                            rip = 5689238
                                                        else:
                                                            raise KeyError(rip)
            else:
                if rip < 5680252:
                    if rip < 5676197:
                        if rip < 5674086:
                            if rip == 5672454:
                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764520 else 0
                                _a = rdx & 4294967295
                                cf = 1 if _a < 2608248169 else 0
                                rdi = 1 if _a ^ 2147483648 < 460764521 else 0
                                rbx = rdi + rdi & 4294967295
                                rsi = rax + (rax << 1) - rbx + rcx & 4294967295
                                rdi = rdi + rcx & 4294967295
                                rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                rax = _v1 & 18446744073709551615
                                rcx = 5672454
                                rax = rax + 5672454 & 18446744073709551615
                                r11 = r13
                                steps += 1
                                rip = rax
                            else:
                                if rip == 5673560:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764534 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248183 else 0
                                    rsi = 1 if _a ^ 2147483648 < 460764535 else 0
                                    rax = rax + rax & 4294967295
                                    rax = rax + (rax << 1) + (rsi << 3) & 4294967295
                                    rcx = rdi - rax & 4294967295
                                    rdi = rdi + rsi & 4294967295
                                    rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rsi = 5673560
                                    rax = rax + 5673560 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip == 5673892:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764499 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248148 else 0
                                        rdi = 1 if _a ^ 2147483648 < 460764500 else 0
                                        rcx = rdi + rdi & 4294967295
                                        rcx = rcx + (rcx << 2) & 4294967295
                                        rax = rax + rax & 4294967295
                                        rcx = rcx - rax + rsi & 4294967295
                                        rdi = rdi + rsi & 4294967295
                                        rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rsi = 5673892
                                        rax = rax + 5673892 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip < 5673201:
                                            if rip == 5672864:
                                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764506 else 0
                                                _a = rdx & 4294967295
                                                cf = 1 if _a < 2608248155 else 0
                                                rdi = 1 if _a ^ 2147483648 < 460764507 else 0
                                                rbx = rdi + rdi & 4294967295
                                                rsi = rax + (rax << 1) - rbx + rcx & 4294967295
                                                rdi = rdi + rcx & 4294967295
                                                rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                rax = _v1 & 18446744073709551615
                                                rcx = 5672864
                                                rax = rax + 5672864 & 18446744073709551615
                                                rdi = r13
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5672728:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764433 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248082 else 0
                                                    rsi = 1 if _a ^ 2147483648 < 460764434 else 0
                                                    rax = rax + (rax << 2) + (rsi << 1) & 4294967295
                                                    rcx = rbx - rax & 4294967295
                                                    rbx = rbx + rsi & 4294967295
                                                    rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rsi = 5672728
                                                    rax = rax + 5672728 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5672924:
                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764505 else 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248154 else 0
                                                        rcx = 1 if _a ^ 2147483648 < 460764506 else 0
                                                        rdx = (rcx << 4) - rcx - rcx & 4294967295
                                                        rax = rax + (rax << 2) & 4294967295
                                                        r13 = rax + (rax << 1) + rdx + rsi & 4294967295
                                                        rsi = rsi + rcx & 4294967295
                                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5672924
                                                        rax = rax + 5672924 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5672991:
                                                            r13 = r13 - 1210 & 4294967295
                                                            rcx = f_832
                                                            r8 = r8 & 4294967295 ^ 1240665234
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rdx = r11 + r11 & 2
                                                            rdx = rdx + (rdx << 1) & 4294967295 ^ 851425820
                                                            r11 = r11 & 4294967295 ^ 1548011020
                                                            rsi = r11 + rdx & 4294967295
                                                            rdx = rdx + r11 - 851425818 & 4294967295
                                                            rsi = rsi + rsi - 1702851636 & 1824739184
                                                            rdx = rdx - rsi + 912369592 & 4294967295
                                                            rsi = rdx ^ 912369592
                                                            rdi = -(rsi + rsi + 14466 & 3096022042) & 4294967295
                                                            rsi = rsi + rdi + 1548018254 & 4294967295 ^ 1548011021
                                                            rdi = rsi * 13000 & 4294967295 ^ 2147351255
                                                            rsi = (rsi * 26000 & 4294702496) + rdi - 2147351255 & 4294967295
                                                            rdi = ((rsi * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rsi = rsi - rdi & 4294967295
                                                            rdi = 13936
                                                            rdx = (rdx ^ (_ro0_u[rsi] if rsi < _ro0_n else rdmem((13936 + (rsi << 2)) & 0xffffffffffffffff, 4)))
                                                            rdx = rdx >> 16 ^ 13199
                                                            rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rdx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rdx = f_3680
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5684819
                                                                break
                                                            rax = rax ^ 1548011021
                                                            _ma = rdx + (rax << 2) & 18446744073709551615
                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                vreg[(_ma - 1075838976) >> 2] = (rcx & 0xffffffff)
                                                            else:
                                                                wrmem(_ma, 4, (rcx & 0xffffffff))
                                                            steps += 1
                                                            rip = 5689406
                                                        else:
                                                            if rip < 5672713:
                                                                if rip == 5672294:
                                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764446 else 0
                                                                    _a = rdx & 4294967295
                                                                    cf = 1 if _a < 2608248095 else 0
                                                                    rsi = 1 if _a ^ 2147483648 < 460764447 else 0
                                                                    rdx = rsi - rax & 4294967295
                                                                    rbx = rcx + (rdx << 2) & 4294967295
                                                                    rcx = rcx + rsi & 4294967295
                                                                    rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v1 & 18446744073709551615
                                                                    rcx = 5672294
                                                                    rax = rax + 5672294 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                elif rip == 5672514:
                                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764519 else 0
                                                                    _a = rdx & 4294967295
                                                                    cf = 1 if _a < 2608248168 else 0
                                                                    rcx = 1 if _a ^ 2147483648 < 460764520 else 0
                                                                    rdx = rcx + (rcx << 2) & 4294967295
                                                                    rdi = (rax << 4) - rax - rax & 4294967295
                                                                    r13 = rdi + (rdx << 1) + rsi & 4294967295
                                                                    rsi = rsi + rcx & 4294967295
                                                                    rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r11 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v1 & 18446744073709551615
                                                                    rcx = 5672514
                                                                    rax = rax + 5672514 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                elif rip == 5672578:
                                                                    r13 = r13 - 1162 & 4294967295
                                                                    rax = -(r14 + r14 + 2 & 318158226) & 4294967295
                                                                    rcx = r14 + rax + 159079114 & 4294967295
                                                                    r9 = r9 & 4294967295 ^ 3757026803
                                                                    r10 = r10 & 3219086304
                                                                    rax = r10 + r9 + 631982493 & 4294967295
                                                                    rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                    rax = rax - rdx & 4294967295
                                                                    rdx = rax ^ 2113457899
                                                                    rax = rdx + ((rax & 52971) << 1) - 2113457899 & 4294967295
                                                                    rdx = 13936
                                                                    rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                                    rcx = rcx >> 16 ^ 3221
                                                                    rax = f_832
                                                                    rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                    rdi = rdi ^ 1548011021
                                                                    rsp = rsp - 8 & 18446744073709551615
                                                                    wrmem(rsp, 8, 5672713)
                                                                    rax = alloc(rdi)
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5672713
                                                                        break
                                                                    f_3528 = rax
                                                                    steps += 1
                                                                    rip = 5689406
                                                                else:
                                                                    raise KeyError(rip)
                                                            else:
                                                                if rip == 5672786:
                                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764432 else 0
                                                                    _a = rdx & 4294967295
                                                                    cf = 1 if _a < 2608248081 else 0
                                                                    rsi = 1 if _a ^ 2147483648 < 460764433 else 0
                                                                    rdx = rsi * 4294965903 & 4294967295
                                                                    rdi = rax + (rax << 1) & 4294967295
                                                                    rbx = rax + (rdi << 2) + rdx + rcx & 4294967295
                                                                    rcx = rcx + rsi & 4294967295
                                                                    rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v1 & 18446744073709551615
                                                                    rcx = 5672786
                                                                    rax = rax + 5672786 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                elif rip == 5672713:
                                                                    f_3528 = rax
                                                                    steps += 1
                                                                    rip = 5689406
                                                                elif rip == 5672848:
                                                                    cf = 1 if f_3408 & 4294967295 < 1 else 0
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5689230
                                                                        break
                                                                    rax = 1548011021
                                                                    rax = 1548011021 - cf & 4294967295
                                                                    steps += 1
                                                                    rip = 5689238
                                                                else:
                                                                    raise KeyError(rip)
                                        else:
                                            if rip == 5673201:
                                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764465 else 0
                                                _a = rdx & 4294967295
                                                cf = 1 if _a < 2608248114 else 0
                                                rcx = 1 if _a ^ 2147483648 < 460764466 else 0
                                                rbx = (rcx << 3) - rcx & 4294967295
                                                rax = rax + (rax << 2) & 4294967295
                                                rdi = rax + (rax << 1) + rbx + rsi & 4294967295
                                                rsi = rsi + rcx & 4294967295
                                                rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                rax = _v1 & 18446744073709551615
                                                rcx = 5673201
                                                rax = rax + 5673201 & 18446744073709551615
                                                rbx = r13
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5674025:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764456 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248105 else 0
                                                    rdi = 1 if _a ^ 2147483648 < 460764457 else 0
                                                    rcx = rdi + (rdi << 1) & 4294967295
                                                    rax = rax + (rax << 3) & 4294967295
                                                    rcx = rax + (rcx << 1) + rsi & 4294967295
                                                    rsi = rsi + rdi & 4294967295
                                                    rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rsi = 5674025
                                                    rax = rax + 5674025 & 18446744073709551615
                                                    rdi = r13
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5673764:
                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764426 else 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248075 else 0
                                                        rdi = 1 if _a ^ 2147483648 < 460764427 else 0
                                                        rax = rax << 2 & 4294967295
                                                        rsi = rax + (rdi << 3) + rcx & 4294967295
                                                        rcx = rcx + rdi & 4294967295
                                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5673764
                                                        rax = rax + 5673764 & 18446744073709551615
                                                        rdi = r13
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5673269:
                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764464 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248113 else 0
                                                            rcx = 1 if _a ^ 2147483648 < 460764465 else 0
                                                            rsi = rcx + (rcx << 2) & 4294967295
                                                            rsi = rsi + (rsi << 1) & 4294967295
                                                            rax = rax + (rax << 3) & 4294967295
                                                            r13 = rsi + (rax << 1) + rdi & 4294967295
                                                            rdi = rdi + rcx & 4294967295
                                                            rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rbx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5673269
                                                            rax = rax + 5673269 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            if rip < 5673821:
                                                                if rip == 5673329:
                                                                    rax = 0
                                                                    rcx = 0
                                                                    _a = rdx & 4294967295
                                                                    cf = 1 if _a < 2608248111 else 0
                                                                    rax = 1 if _a != 2608248111 else 0
                                                                    rcx = 1 if _a == 2608248111 else 0
                                                                    r15 = rax * 4294965983 - rcx + r13 & 4294967295
                                                                    r13 = r13 + rcx & 4294967295
                                                                    rax = (r13 - 4294967296 if r13 & 2147483648 else r13) & 18446744073709551615
                                                                    r13 = 1345152
                                                                    _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v1 & 18446744073709551615
                                                                    rcx = 5673329
                                                                    rax = rax + 5673329 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                elif rip == 5673389:
                                                                    r15 = r15 - 1312 & 4294967295
                                                                    rax = -(r14 + r14 + 2 & 2382578140) & 4294967295
                                                                    rax = rax + r14 + 1191289071 & 4294967295
                                                                    rcx = -(r14 + r14 + 14468 & 3096022042) & 4294967295
                                                                    rcx = rcx + r14 + 1548018255 & 4294967295 ^ 1548011021
                                                                    rdx = rcx * 13000 & 4294967295
                                                                    rcx = rcx * 26000 & 3096022032
                                                                    rdx = rdx - rcx + 1548011021 & 4294967295 ^ 1548011021
                                                                    rcx = ((rdx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                    rdx = rdx - rcx & 4294967295
                                                                    rcx = 13936
                                                                    rax = (rax ^ (_ro0_u[rdx] if rdx < _ro0_n else rdmem((13936 + (rdx << 2)) & 0xffffffffffffffff, 4)))
                                                                    rax = rax >> 16 ^ 17135
                                                                    rcx = f_832
                                                                    rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                    rdi = rdi ^ 1548011021
                                                                    rsp = rsp - 8 & 18446744073709551615
                                                                    wrmem(rsp, 8, 5673542)
                                                                    rax = alloc(rdi)
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5673542
                                                                        break
                                                                    f_3536 = rax
                                                                    r13 = r15
                                                                    steps += 1
                                                                    rip = 5689406
                                                                elif rip == 5673542:
                                                                    f_3536 = rax
                                                                    r13 = r15
                                                                    steps += 1
                                                                    rip = 5689406
                                                                else:
                                                                    raise KeyError(rip)
                                                            else:
                                                                if rip == 5673821:
                                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764425 else 0
                                                                    _a = rdx & 4294967295
                                                                    cf = 1 if _a < 2608248074 else 0
                                                                    rcx = 1 if _a ^ 2147483648 < 460764426 else 0
                                                                    rax = rax + rcx & 4294967295
                                                                    rbx = rax * 4294965876 + rsi & 4294967295
                                                                    rsi = rsi + rcx & 4294967295
                                                                    rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v1 & 18446744073709551615
                                                                    rcx = 5673821
                                                                    rax = rax + 5673821 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                else:
                                                                    if rip == 5673877:
                                                                        cf = 1 if f_3536 & 4294967295 < 1 else 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5689230
                                                                            break
                                                                        rax = 1548011021
                                                                        rax = 1548011021 - cf & 4294967295
                                                                        steps += 1
                                                                        rip = 5689238
                                                                    elif rip == 5673952:
                                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764498 else 0
                                                                        _a = rdx & 4294967295
                                                                        cf = 1 if _a < 2608248147 else 0
                                                                        rsi = 1 if _a ^ 2147483648 < 460764499 else 0
                                                                        rbx = rsi * 4294966069 & 4294967295
                                                                        rax = rax + rax & 4294967295
                                                                        rbx = rbx - rax + rcx & 4294967295
                                                                        rcx = rcx + rsi & 4294967295
                                                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v1 & 18446744073709551615
                                                                        rcx = 5673952
                                                                        rax = rax + 5673952 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5674011:
                                                                        cf = 1 if f_3496 & 4294967295 < 1 else 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5689230
                                                                            break
                                                                        rax = 1548011021
                                                                        rax = 1548011021 - cf & 4294967295
                                                                        steps += 1
                                                                        rip = 5689238
                                                                    else:
                                                                        raise KeyError(rip)
                        else:
                            if rip < 5674881:
                                if rip == 5674758:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764513 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248162 else 0
                                    rdi = 1 if _a ^ 2147483648 < 460764514 else 0
                                    rsi = (rdi << 3) - rdi & 4294967295
                                    rax = rax + (rax << 2) & 4294967295
                                    rsi = rsi - rax + rcx & 4294967295
                                    rcx = rcx + rdi & 4294967295
                                    rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rcx = 5674758
                                    rax = rax + 5674758 & 18446744073709551615
                                    rdi = r13
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip == 5674822:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764512 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248161 else 0
                                        rcx = 1 if _a ^ 2147483648 < 460764513 else 0
                                        rdx = rcx + (rcx << 2) & 4294967295
                                        rax = rax + (rax << 1) + rdx & 4294967295
                                        r13 = rsi - rax & 4294967295
                                        rsi = rsi + rcx & 4294967295
                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5674822
                                        rax = rax + 5674822 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    else:
                                        if rip == 5674489:
                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764440 else 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248089 else 0
                                            rdi = 1 if _a ^ 2147483648 < 460764441 else 0
                                            rax = rax + rax & 4294967295
                                            rax = rax + (rax << 1) + (rdi << 1) & 4294967295
                                            rsi = rcx - rax & 4294967295
                                            rcx = rcx + rdi & 4294967295
                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rcx = 5674489
                                            rax = rax + 5674489 & 18446744073709551615
                                            rdi = r13
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip == 5674551:
                                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764439 else 0
                                                _a = rdx & 4294967295
                                                cf = 1 if _a < 2608248088 else 0
                                                rcx = 1 if _a ^ 2147483648 < 460764440 else 0
                                                r13 = rcx + (rcx << 2) - rax + rsi & 4294967295
                                                rsi = rsi + rcx & 4294967295
                                                rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                rax = _v1 & 18446744073709551615
                                                rcx = 5674551
                                                rax = rax + 5674551 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5674269:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764527 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248176 else 0
                                                    rsi = 1 if _a ^ 2147483648 < 460764528 else 0
                                                    rcx = rsi + (rsi << 2) & 4294967295
                                                    rcx = rcx + (rcx << 1) & 4294967295
                                                    rax = rax + (rax << 1) & 4294967295
                                                    rcx = rcx + (rax << 2) + rbx & 4294967295
                                                    rbx = rbx + rsi & 4294967295
                                                    rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rsi = 5674269
                                                    rax = rax + 5674269 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5674086:
                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764455 else 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248104 else 0
                                                        rsi = 1 if _a ^ 2147483648 < 460764456 else 0
                                                        rdx = rsi + (rsi << 1) & 4294967295
                                                        rax = rdx + (rax << 1) & 4294967295
                                                        r13 = rcx - rax & 4294967295
                                                        rcx = rcx + rsi & 4294967295
                                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5674086
                                                        rax = rax + 5674086 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5674145:
                                                            r13 = r13 - 1327 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 350243380) & 4294967295
                                                            rax = rax + r14 + 175121691 & 4294967295
                                                            r9 = r9 & 4294967295 ^ 4286540157
                                                            r10 = r10 & 4278113008
                                                            rcx = r10 + r9 + 102469139 & 4294967295
                                                            rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rcx = rcx - rdx & 4294967295
                                                            rdx = 13936
                                                            rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                            rax = rax >> 16 ^ 3998
                                                            rcx = f_832
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            r8 = r8 & 4294967295 ^ 1240665234
                                                            rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rdx = f_3360
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5684973
                                                                break
                                                            rcx = rcx ^ 1548011021
                                                            _ma = rdx + (rcx << 2) & 18446744073709551615
                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                            else:
                                                                wrmem(_ma, 4, (rax & 0xffffffff))
                                                            steps += 1
                                                            rip = 5689406
                                                        else:
                                                            if rip == 5674331:
                                                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764526 else 0
                                                                _a = rdx & 4294967295
                                                                cf = 1 if _a < 2608248175 else 0
                                                                rsi = 1 if _a ^ 2147483648 < 460764527 else 0
                                                                rdx = rsi + rsi & 4294967295
                                                                rdx = rdx + (rdx << 1) & 4294967295
                                                                rax = rdx + (rax << 2) & 4294967295
                                                                rbx = rcx - rax & 4294967295
                                                                rsi = rsi + rcx & 4294967295
                                                                rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v1 & 18446744073709551615
                                                                rcx = 5674331
                                                                rax = rax + 5674331 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            elif rip == 5674607:
                                                                rax = -(r14 + r14 + 2 & 1763194628) & 4294967295
                                                                rax = rax + r14 + 881597315 & 4294967295
                                                                rcx = 7234 + r14 & 4294967295
                                                                rdx = rcx ^ 3587144189
                                                                rcx = rdx + ((rcx & 3587144189) << 1) & 4294967295
                                                                rcx = rcx * 13000 + 1880442968 & 4294967295
                                                                rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                rcx = rcx - rdx & 4294967295
                                                                rdx = 13936
                                                                rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                                r13 = r13 - 1382 & 4294967295
                                                                rax = rax >> 16
                                                                rcx = rax ^ 1548023663
                                                                f_212 = f_212 & 18446744069414584320 | rcx
                                                                rcx = f_832
                                                                rax = rax ^ 12642
                                                                rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                rdi = rdi ^ 1548011021
                                                                rsp = rsp - 8 & 18446744073709551615
                                                                wrmem(rsp, 8, 5674745)
                                                                rax = alloc(rdi)
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5674745
                                                                    break
                                                                f_3720 = rax
                                                                steps += 1
                                                                rip = 5689406
                                                            elif rip == 5674745:
                                                                f_3720 = rax
                                                                steps += 1
                                                                rip = 5689406
                                                            else:
                                                                raise KeyError(rip)
                            else:
                                if rip < 5675979:
                                    if rip == 5674881:
                                        rax = -(r14 + r14 + 2 & 2106735754) & 4294967295
                                        rcx = r14 + rax + 1053367878 & 4294967295
                                        r9 = r9 & 4294967295 ^ 1853881047
                                        r10 = r10 & 3707762080
                                        rax = r10 + r9 - 1759839047 & 4294967295
                                        rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                        rax = rax - rdx & 4294967295
                                        rdx = 13936
                                        rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                        r13 = r13 - 1178 & 4294967295
                                        rax = rcx & 65535 ^ 37114
                                        rdx = f_832
                                        rcx = rcx >> 16 ^ 15143
                                        rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                        rsi = 1548011021
                                        rcx = rcx ^ 1548011021
                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                        rdx = 2746956274
                                        rax = rax ^ 2746956274
                                        rdx = rax + rcx & 4294967295
                                        rax = rax + rcx + 1 & 4294967295
                                        rcx = rdx + rdx + 2 & 3096022042
                                        rax = rax - rcx + 1548011021 & 4294967295
                                        rbx = r13
                                        steps += 1
                                        rip = 5689238
                                    else:
                                        if rip == 5675475:
                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764489 else 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248138 else 0
                                            rcx = 1 if _a ^ 2147483648 < 460764490 else 0
                                            rbx = rcx * 4294966041 & 4294967295
                                            rax = rax + (rax << 1) & 4294967295
                                            rbx = rbx - rax + rdi & 4294967295
                                            rdi = rdi + rcx & 4294967295
                                            rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                            rcx = 1345152
                                            _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rcx = 5675475
                                            rax = rax + 5675475 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip < 5675624:
                                                if rip == 5675554:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764444 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248093 else 0
                                                    rcx = 1 if _a ^ 2147483648 < 460764445 else 0
                                                    rdx = (rcx << 3) - rcx & 4294967295
                                                    rax = rax + (rax << 1) & 4294967295
                                                    r13 = rdx + (rax << 1) + rbx & 4294967295
                                                    rbx = rbx + rcx & 4294967295
                                                    rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                                    rcx = 1345152
                                                    _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rcx = 5675554
                                                    rax = rax + 5675554 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5675173:
                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764541 else 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248190 else 0
                                                        rdi = 1 if _a ^ 2147483648 < 460764542 else 0
                                                        rsi = rdi + (rdi + (rdi << 3) << 2) & 4294967295
                                                        rsi = rsi + (rax << 1) + rcx & 4294967295
                                                        rcx = rcx + rdi & 4294967295
                                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5675173
                                                        rax = rax + 5675173 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5675231:
                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764540 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248189 else 0
                                                            rcx = 1 if _a ^ 2147483648 < 460764541 else 0
                                                            rbx = (rcx << 3) - rax + rsi & 4294967295
                                                            rcx = rcx + rsi & 4294967295
                                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5675231
                                                            rax = rax + 5675231 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            if rip == 5675046:
                                                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764485 else 0
                                                                _a = rdx & 4294967295
                                                                cf = 1 if _a < 2608248134 else 0
                                                                rcx = 1 if _a ^ 2147483648 < 460764486 else 0
                                                                rax = rax << 2 & 4294967295
                                                                rdi = rax + (rcx << 1) & 4294967295
                                                                rax = rsi - rdi & 4294967295
                                                                rsi = rsi + rcx & 4294967295
                                                                rcx = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rcx = _v1 & 18446744073709551615
                                                                rsi = 5675046
                                                                rcx = rcx + 5675046 & 18446744073709551615
                                                                steps += 1
                                                                rip = rcx
                                                            else:
                                                                if rip == 5675103:
                                                                    rcx = 1 if rdx & 4294967295 ^ 2147483648 > 460764484 else 0
                                                                    _a = rdx & 4294967295
                                                                    cf = 1 if _a < 2608248133 else 0
                                                                    rsi = 1 if _a ^ 2147483648 < 460764485 else 0
                                                                    rcx = rcx + rsi & 4294967295
                                                                    rbx = rcx * 4294966024 + rax & 4294967295
                                                                    rax = rax + rsi & 4294967295
                                                                    rax = rax - 4294967296 if rax & 2147483648 else rax
                                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v1 & 18446744073709551615
                                                                    rcx = 5675103
                                                                    rax = rax + 5675103 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                else:
                                                                    if rip < 5675323:
                                                                        if rip == 5675157:
                                                                            cf = 1 if f_3600 & 4294967295 < 1 else 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5689230
                                                                                break
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5689238
                                                                        elif rip == 5675287:
                                                                            rbx = rbx - 1096 & 4294967295
                                                                            cf = 1 if f_3528 & 4294967295 < 1 else 0
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            f_212 = f_212 & 18446744069414584320 | rax
                                                                            steps += 1
                                                                            rip = 5689238
                                                                        else:
                                                                            raise KeyError(rip)
                                                                    else:
                                                                        if rip == 5675323:
                                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764417 else 0
                                                                            _a = rdx & 4294967295
                                                                            cf = 1 if _a < 2608248066 else 0
                                                                            rsi = 1 if _a ^ 2147483648 < 460764418 else 0
                                                                            rdx = rsi + (rsi << 1) & 4294967295
                                                                            rbx = rax * 4294965845 - rdx + rcx & 4294967295
                                                                            rcx = rcx + rsi & 4294967295
                                                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v1 & 18446744073709551615
                                                                            rcx = 5675323
                                                                            rax = rax + 5675323 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5675539:
                                                                            cf = 1 if f_3464 & 4294967295 < 1 else 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5689230
                                                                                break
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5689238
                                                                        else:
                                                                            raise KeyError(rip)
                                            else:
                                                if rip == 5675768:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764517 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248166 else 0
                                                    rcx = 1 if _a ^ 2147483648 < 460764518 else 0
                                                    r13 = rcx + (rcx << 2) - rax + rbx & 4294967295
                                                    rbx = rbx + rcx & 4294967295
                                                    rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                                    rcx = 1345152
                                                    _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rcx = 5675768
                                                    rax = rax + 5675768 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                elif rip == 5675830:
                                                    r13 = r13 - 1165 & 4294967295
                                                    r9 = r9 & 4294967295 ^ 2136692671
                                                    r10 = r10 & 4273385328
                                                    rax = -(r14 + r14 + 2 & 3798987724) & 4294967295
                                                    rcx = r14 + rax + 1899493863 & 4294967295
                                                    rdx = f_832
                                                    r8 = r8 & 4294967295 ^ 1240665234
                                                    rsi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rax = r10 + r9 - 2042650671 & 4294967295
                                                    rdi = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                    rax = rax - rdi & 4294967295
                                                    rdi = -(rax + rax & 101402) & 4294967295
                                                    rax = rax + rdi + 1548011021 & 4294967295 ^ 1548011021
                                                    rdi = 13936
                                                    rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                    rcx = rcx >> 16 ^ 29913
                                                    rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rcx = f_3464
                                                    steps += 1
                                                    if steps >= max_steps:
                                                        rip = 5687883
                                                        break
                                                    rsi = rsi ^ 1548011021
                                                    _ma = rcx + (rsi << 2) & 18446744073709551615
                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                        vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                    else:
                                                        wrmem(_ma, 4, (rax & 0xffffffff))
                                                    steps += 1
                                                    rip = 5689406
                                                elif rip == 5675624:
                                                    r13 = r13 - 1367 & 4294967295
                                                    rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                    rax = rax + r14 + 1548011022 & 4294967295
                                                    rcx = rax ^ 1548011021
                                                    rdx = rcx * 13000 & 4294967295 ^ 2526802775
                                                    rcx = (rcx * 26000 & 758638240) + rdx + 1862193521 & 4294967295
                                                    rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                    rcx = rcx - rdx & 4294967295
                                                    rdx = 13936
                                                    rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                    rax = rax >> 16 ^ 22954
                                                    rcx = f_832
                                                    rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rcx = f_3408
                                                    rax = rax ^ 1548011021
                                                    rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + rax) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                                    rax = rax ^ 48
                                                    steps += 1
                                                    if steps >= max_steps:
                                                        rip = 5679973
                                                        break
                                                    rcx = -(rax + rax & 26) & 4294967295
                                                    rax = rax + rcx + 1548011021 & 4294967295
                                                    rbx = r13
                                                    steps += 1
                                                    rip = 5689238
                                                else:
                                                    raise KeyError(rip)
                                else:
                                    if rip == 5675979:
                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764430 else 0
                                        _a = rdx & 4294967295
                                        cf = 1 if _a < 2608248079 else 0
                                        rcx = 1 if _a ^ 2147483648 < 460764431 else 0
                                        rdx = rcx + (rcx << 1) & 4294967295
                                        rax = rax + rax & 4294967295
                                        rbx = rax + (rdx << 1) + rsi & 4294967295
                                        rsi = rsi + rcx & 4294967295
                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                        rcx = 1345152
                                        _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                        rax = _v1 & 18446744073709551615
                                        rcx = 5675979
                                        rax = rax + 5675979 & 18446744073709551615
                                        steps += 1
                                        rip = rax
                                    elif rip == 5676041:
                                        rbx = rbx - 1407 & 4294967295
                                        rax = -(r14 + r14 + 2 & 1939287870) & 4294967295
                                        rcx = r14 + rax + 969643936 & 4294967295
                                        rax = f_832
                                        r8 = r8 & 4294967295 ^ 1240665234
                                        rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                        r9 = r9 & 4294967295 ^ 535814143
                                        r10 = r10 & 1071628272
                                        rsi = r10 + r9 - 441772143 & 4294967295
                                        rdi = ((rsi * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                        rsi = rsi - rdi & 4294967295
                                        rdi = 13936
                                        rcx = (rcx ^ (_ro0_u[rsi] if rsi < _ro0_n else rdmem((13936 + (rsi << 2)) & 0xffffffffffffffff, 4)))
                                        rcx = rcx >> 16
                                        rsi = rcx ^ 1548024360
                                        f_212 = f_212 & 18446744069414584320 | rsi
                                        rcx = rcx ^ 15397
                                        _a = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                        r11 = rdx if _a == 1548011021 else r11
                                        r11 = r11 & 4294967295 ^ 1548011021
                                        r13 = rbx
                                        r14 = r11
                                        steps += 1
                                        rip = 5689406
                                    else:
                                        raise KeyError(rip)
                    else:
                        if rip == 5679421:
                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764521 else 0
                            _a = rdx & 4294967295
                            cf = 1 if _a < 2608248170 else 0
                            rcx = 1 if _a ^ 2147483648 < 460764522 else 0
                            rax = rcx + (rax << 3) & 4294967295
                            rbx = rsi - rax & 4294967295
                            rsi = rsi + rcx & 4294967295
                            rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r11 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                            rax = _v1 & 18446744073709551615
                            rcx = 5679421
                            rax = rax + 5679421 & 18446744073709551615
                            steps += 1
                            rip = rax
                        else:
                            if rip < 5678982:
                                if rip == 5676856:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764423 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248072 else 0
                                    rsi = 1 if _a ^ 2147483648 < 460764424 else 0
                                    rcx = rsi + (rsi << 2) & 4294967295
                                    rax = rax + (rax << 2) & 4294967295
                                    rcx = rcx + (rax << 1) + rbx & 4294967295
                                    rbx = rbx + rsi & 4294967295
                                    rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                    rdx = 1345152
                                    _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rdx = 5676856
                                    rax = rax + 5676856 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip < 5678199:
                                        if rip == 5678139:
                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764481 else 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248130 else 0
                                            rcx = 1 if _a ^ 2147483648 < 460764482 else 0
                                            rbx = rcx + rcx & 4294967295
                                            rax = rax + rax & 4294967295
                                            rax = rax + (rax << 1) & 4294967295
                                            rbx = rbx - rax + r13 & 4294967295
                                            rcx = rcx + r13 & 4294967295
                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r11 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rcx = 5678139
                                            rax = rax + 5678139 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip < 5677013:
                                                if rip == 5676543:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764531 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248180 else 0
                                                    rcx = 1 if _a ^ 2147483648 < 460764532 else 0
                                                    rdx = rcx + (rcx << 3) + (rax << 1) + r13 & 4294967295
                                                    r13 = r13 + rcx & 4294967295
                                                    rax = (r13 - 4294967296 if r13 & 2147483648 else r13) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rsi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rcx = 5676543
                                                    rax = rax + 5676543 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5676599:
                                                        rdx = rdx - 1122 & 4294967295
                                                        rax = 1 + r14 & 4294967295
                                                        rcx = r14 + r14 + 2 & 4294967295
                                                        rsi = 4 + (r14 << 2) & 1748
                                                        rcx = rcx - rsi + 17258 & 4294967295
                                                        rsi = rcx & 14466 ^ 285210879
                                                        rcx = rcx & 14464
                                                        rdi = rax ^ 7233
                                                        rcx = rdi + (rcx << 1) & 4294967295
                                                        rdi = rcx + rsi & 4294967295
                                                        rcx = rcx + rsi - 285210877 & 4294967295
                                                        rsi = rdi + rdi - 570421754 & 3096022042
                                                        rcx = rcx - rsi + 1548011021 & 4294967295
                                                        f_212 = f_212 & 18446744069414584320 | rcx
                                                        rcx = rcx ^ 1548011021
                                                        rsi = rcx * 13000 & 4294967295 ^ 4294966462
                                                        rcx = (rcx * 26000 & 4294965616) + rsi + 834 & 4294967295
                                                        rsi = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rcx = rcx - rsi & 4294967295
                                                        rsi = 13936
                                                        rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                        rcx = rax & 65535 ^ 36543
                                                        rax = rax >> 16
                                                        rsi = f_832
                                                        rax = rax ^ 1518
                                                        rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rsi + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rsi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rdi = 1548011021
                                                        rax = rax ^ 1548011021
                                                        f_212 = f_212 & 18446744069414584320 | rcx
                                                        rcx = rcx ^ 1548011021
                                                        cf = 1 if rcx < rax else 0
                                                        rax = 1548011021
                                                        rax = 1548011021 - cf & 4294967295
                                                        r8 = r8 & 4294967295 ^ 1240665234
                                                        _ma = rsi + (r8 << 2) & 18446744073709551615
                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                            vreg[(_ma - 1075838976) >> 2] = rax
                                                        else:
                                                            wrmem(_ma, 4, rax)
                                                        r13 = rdx
                                                        steps += 1
                                                        rip = 5689406
                                                    else:
                                                        if rip == 5676197:
                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764503 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248152 else 0
                                                            rcx = 1 if _a ^ 2147483648 < 460764504 else 0
                                                            rdx = rcx + (rcx << 2) & 4294967295
                                                            rax = rax + (rax << 1) + rdx & 4294967295
                                                            rbx = r13 - rax & 4294967295
                                                            r13 = r13 + rcx & 4294967295
                                                            rax = (r13 - 4294967296 if r13 & 2147483648 else r13) & 18446744073709551615
                                                            rcx = 1345152
                                                            _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5676197
                                                            rax = rax + 5676197 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5676348:
                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764461 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248110 else 0
                                                            rcx = 1 if _a ^ 2147483648 < 460764462 else 0
                                                            rdx = rcx + (rcx + (rcx << 2) << 1) & 4294967295
                                                            r13 = (rax << 3) - rax + rdx + rdi & 4294967295
                                                            rdi = rdi + rcx & 4294967295
                                                            rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rbx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5676348
                                                            rax = rax + 5676348 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5676416:
                                                            r13 = r13 - 1319 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 3385914640) & 4294967295
                                                            rcx = r14 + rax + 1692957321 & 4294967295
                                                            rax = f_832
                                                            r8 = r8 & 4294967295 ^ 1240665234
                                                            rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            r9 = r9 & 4294967295 ^ 3471801567
                                                            r10 = r10 & 2648635824
                                                            rsi = r10 + r9 + 917207729 & 4294967295
                                                            rdi = ((rsi * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rsi = rsi - rdi & 4294967295
                                                            rdi = 13936
                                                            rcx = (rcx ^ (_ro0_u[rsi] if rsi < _ro0_n else rdmem((13936 + (rsi << 2)) & 0xffffffffffffffff, 4)))
                                                            rcx = rcx >> 16 ^ 24838
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rcx = f_3496
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5685965
                                                                break
                                                            rdx = rdx ^ 1548011021
                                                            _ma = rcx + (rdx << 2) & 18446744073709551615
                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                            else:
                                                                wrmem(_ma, 4, (rax & 0xffffffff))
                                                            steps += 1
                                                            rip = 5689406
                                                        else:
                                                            raise KeyError(rip)
                                            else:
                                                if rip < 5677494:
                                                    if rip < 5677305:
                                                        if rip == 5677235:
                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764453 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248102 else 0
                                                            rcx = 1 if _a ^ 2147483648 < 460764454 else 0
                                                            rdx = rcx << 2
                                                            rbx = rax * 4294965955 - rdx + r13 & 4294967295
                                                            rcx = rcx + r13 & 4294967295
                                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                            rcx = 1345152
                                                            _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5677235
                                                            rax = rax + 5677235 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5677013:
                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764496 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248145 else 0
                                                            rcx = 1 if _a ^ 2147483648 < 460764497 else 0
                                                            rax = rax + rax & 4294967295
                                                            rax = rax + (rax << 1) + (rcx << 2) & 4294967295
                                                            r13 = rbx - rax & 4294967295
                                                            rbx = rbx + rcx & 4294967295
                                                            rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                                            rcx = 1345152
                                                            _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5677013
                                                            rax = rax + 5677013 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5677080:
                                                            r13 = r13 - 1235 & 4294967295
                                                            rax = -(r14 + r14 + 14468 & 3096022042) & 4294967295
                                                            rax = rax + r14 + 1548018255 & 4294967295 ^ 1548011021
                                                            rcx = rax * 13000 & 4294967295
                                                            rax = rax * 26000 & 3096022032
                                                            rcx = rcx - rax + 1548011021 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 1648882516) & 4294967295
                                                            rax = rax + r14 + 824441259 & 4294967295
                                                            rcx = rcx ^ 1548011021
                                                            rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rcx = rcx - rdx & 4294967295
                                                            rdx = 13936
                                                            rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                            rax = rax >> 16 ^ 13517
                                                            rcx = f_832
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            f_212 = f_212 & 18446744069414584320 | rax
                                                            rcx = f_3584
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5688500
                                                                break
                                                            rax = rax ^ 1548011021
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rbx = r13
                                                            steps += 1
                                                            rip = 5689238
                                                        else:
                                                            raise KeyError(rip)
                                                    else:
                                                        if rip == 5677424:
                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764524 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248173 else 0
                                                            rcx = 1 if _a ^ 2147483648 < 460764525 else 0
                                                            rdx = (rcx << 3) - rcx & 4294967295
                                                            rax = rax + (rax << 1) & 4294967295
                                                            r13 = rdx + (rax << 1) + rdi & 4294967295
                                                            rdi = rdi + rcx & 4294967295
                                                            rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                                            rcx = 1345152
                                                            _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5677424
                                                            rax = rax + 5677424 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5677305:
                                                            rbx = rbx - 1337 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 467751046) & 4294967295
                                                            rax = rax + r14 + 233875524 & 4294967295
                                                            r9 = r9 & 4294967295 ^ 4244625321
                                                            r10 = r10 & 4194283344
                                                            rcx = r10 + r9 + 144383975 & 4294967295
                                                            rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rcx = rcx - rdx & 4294967295
                                                            rdx = 13936
                                                            rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                            rax = rax >> 16
                                                            rcx = f_832
                                                            rax = rax ^ 2078
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            f_212 = f_212 & 18446744069414584320 | rax
                                                            rcx = f_3400
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5688323
                                                                break
                                                            rax = rax ^ 1548011021
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            steps += 1
                                                            rip = 5689238
                                                        else:
                                                            raise KeyError(rip)
                                                else:
                                                    if rip == 5677727:
                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764437 else 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248086 else 0
                                                        rcx = 1 if _a ^ 2147483648 < 460764438 else 0
                                                        rdx = rcx + (rcx << 2) & 4294967295
                                                        rax = rax + (rax << 1) & 4294967295
                                                        rbx = rdx + (rax << 1) + r13 & 4294967295
                                                        r13 = r13 + rcx & 4294967295
                                                        rax = (r13 - 4294967296 if r13 & 2147483648 else r13) & 18446744073709551615
                                                        rcx = 1345152
                                                        _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5677727
                                                        rax = rax + 5677727 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5677792:
                                                            rbx = rbx - 1388 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 336013184) & 4294967295
                                                            rax = rax + r14 + 168006593 & 4294967295
                                                            r9 = r9 & 4294967295 ^ 4025654911
                                                            r10 = r10 & 3756342512
                                                            rcx = r10 + r9 + 363354385 & 4294967295
                                                            rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rcx = rcx - rdx & 4294967295
                                                            rdx = 13936
                                                            rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                            rcx = rax ^ 1403640690
                                                            f_212 = f_212 & 18446744069414584320 | rcx
                                                            rax = rax >> 16 ^ 4077
                                                            rcx = f_832
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rax = rax ^ 1548011021
                                                            rcx = f_1352
                                                            rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + rax) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5685324
                                                                break
                                                            rcx = rax + rax & 26
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5688863
                                                                break
                                                            rcx = -rcx & 4294967295
                                                            rax = rax + rcx + 1548011021 & 4294967295
                                                            steps += 1
                                                            rip = 5689238
                                                        elif rip == 5677494:
                                                            r13 = r13 - 1148 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                            rax = rax + r14 + 1548011022 & 4294967295
                                                            rcx = -(r14 + r14 + 14468 & 3096022042) & 4294967295
                                                            rdx = r14 + rcx + 1548018255 & 4294967295 ^ 1548011021
                                                            rcx = rdx * 13000 & 4294967295
                                                            rdx = rdx * 26000 & 3096022032
                                                            rcx = rcx - rdx + 1548011021 & 4294967295
                                                            rsi = rcx ^ 1548011021
                                                            rdx = -(rsi + rsi - 78246 & 3096022042) & 4294967295
                                                            rdx = rdx + rsi + 1547971898 & 4294967295 ^ 1548011021
                                                            rdi = ((rdx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rdx = rdx - rdi & 4294967295
                                                            rdi = rdx + rdx & 101402
                                                            rdx = rdx - rdi + 1548011021 & 4294967295
                                                            rdx = rcx if rsi <= 39122 else rdx
                                                            rcx = f_832
                                                            r8 = r8 & 4294967295 ^ 1240665234
                                                            rsi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rdx = rdx ^ 1548011021
                                                            rdi = 13936
                                                            rax = (rax ^ (_ro0_u[rdx] if rdx < _ro0_n else rdmem((13936 + (rdx << 2)) & 0xffffffffffffffff, 4)))
                                                            rax = rax >> 16 ^ 22954
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rcx = f_3752
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5687883
                                                                break
                                                            rsi = rsi ^ 1548011021
                                                            _ma = rcx + (rsi << 2) & 18446744073709551615
                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                            else:
                                                                wrmem(_ma, 4, (rax & 0xffffffff))
                                                            steps += 1
                                                            rip = 5689406
                                                        elif rip == 5677930:
                                                            rbx = 1 if rdx & 4294967295 ^ 2147483648 > 460764510 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248159 else 0
                                                            rax = 1 if _a ^ 2147483648 < 460764511 else 0
                                                            rbx = rbx + rbx - rax + r13 & 4294967295
                                                            r13 = r13 + rax & 4294967295
                                                            rax = (r13 - 4294967296 if r13 & 2147483648 else r13) & 18446744073709551615
                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r11 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5677930
                                                            rax = rax + 5677930 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            raise KeyError(rip)
                                    else:
                                        if rip == 5678199:
                                            rbx = rbx - 1289 & 4294967295
                                            rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                            rax = rax + r14 + 1548011022 & 4294967295
                                            r9 = r9 & 4294967295 ^ 3211946935
                                            r10 = r10 & 2128926560
                                            rcx = r10 + r9 + 1177062361 & 4294967295
                                            rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                            rcx = rcx - rdx & 4294967295
                                            rdx = 13936
                                            rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                            rcx = rax & 65535
                                            rax = rax >> 16 ^ 22954
                                            rcx = rcx ^ 26792
                                            rdx = -(rcx + rcx & 100884) & 4294967295
                                            rcx = rcx + rdx + 1834009866 & 4294967295 ^ 769713418
                                            rdx = -(rcx + rcx & 3675542) & 4294967295
                                            rcx = rcx + rdx + 274467531 & 4294967295
                                            rdx = f_832
                                            rcx = rcx ^ 1357646545
                                            rcx = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                            rdx = 1548011021
                                            rax = rax ^ 1548011021
                                            rcx = rcx & -256 | rcx & 255 ^ 13
                                            rax = rax >> (rcx & 31) & 4294967295
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5688854
                                                break
                                            rcx = rax + rax & 3096022042
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5688863
                                                break
                                            rcx = -rcx & 4294967295
                                            rax = rax + rcx + 1548011021 & 4294967295
                                            steps += 1
                                            rip = 5689238
                                        else:
                                            if rip == 5678923:
                                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764493 else 0
                                                _a = rdx & 4294967295
                                                cf = 1 if _a < 2608248142 else 0
                                                rcx = 1 if _a ^ 2147483648 < 460764494 else 0
                                                rdx = (rcx << 3) - rcx & 4294967295
                                                rbx = rdx + (rax << 1) + rsi & 4294967295
                                                rsi = rsi + rcx & 4294967295
                                                rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                rax = _v1 & 18446744073709551615
                                                rcx = 5678923
                                                rax = rax + 5678923 & 18446744073709551615
                                                steps += 1
                                                rip = rax
                                            else:
                                                if rip == 5678599:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764420 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248069 else 0
                                                    rcx = 1 if _a ^ 2147483648 < 460764421 else 0
                                                    rdx = (rcx << 3) - rcx & 4294967295
                                                    rbx = rdx + (rax << 3) + r13 & 4294967295
                                                    r13 = r13 + rcx & 4294967295
                                                    rax = (r13 - 4294967296 if r13 & 2147483648 else r13) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r11 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rcx = 5678599
                                                    rax = rax + 5678599 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5678660:
                                                        rax = r14 + r14 + 2 & 1076799536
                                                        rcx = r14 - rax & 4294967295
                                                        rax = -rax + r14 + 538399769 & 4294967295
                                                        rcx = rcx + rcx + 1076799538 & 4294967295 ^ 1076799536
                                                        rdx = -(rcx + rcx & 14252) & 4294967295
                                                        rcx = rcx + rdx + 15318 & 14466 ^ 2176
                                                        rdx = -(rcx + rcx & 28672) & 4294967295
                                                        rcx = rcx + rdx + 73351017 & 4294967295 ^ 811149667
                                                        rdx = -(rcx + rcx & 118784) & 4294967295
                                                        rcx = rcx + rdx + 154200369 & 4294967295
                                                        rdx = rax ^ 538396761
                                                        rcx = (rcx ^ 1027002169) + rdx & 4294967295
                                                        rdx = rcx ^ 4022017631
                                                        rcx = (rdx + ((rcx & 4022017631) << 1)) * 13000 + 702658504 & 4294967295
                                                        rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rcx = rcx - rdx & 4294967295
                                                        rdx = 13936
                                                        rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                        rbx = rbx - 1443 & 4294967295
                                                        rcx = rax ^ 538399768
                                                        f_212 = f_212 & 18446744069414584320 | rcx
                                                        rax = rax >> 16 ^ 9721
                                                        rcx = f_832
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        r8 = r8 & 4294967295 ^ 1240665234
                                                        rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rdx = f_3600
                                                        rcx = rcx ^ 1548011021
                                                        _ma = rdx + (rcx << 2) & 18446744073709551615
                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                            vreg[(_ma - 1075838976) >> 2] = rax
                                                        else:
                                                            wrmem(_ma, 4, rax)
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5690026
                                                            break
                                                        r13 = rbx & 4294967295
                                                        steps += 1
                                                        rip = 5689406
                                                    else:
                                                        if rip == 5678380:
                                                            rcx = 1 if rdx & 4294967295 ^ 2147483648 > 460764538 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248187 else 0
                                                            rsi = 1 if _a ^ 2147483648 < 460764539 else 0
                                                            r13 = rsi * 4294966195 & 4294967295
                                                            rcx = rcx + (rcx << 1) & 4294967295
                                                            r13 = r13 - rcx + rbx & 4294967295
                                                            rbx = rbx + rsi & 4294967295
                                                            rcx = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                                            rax = 1345152
                                                            _v1 = (_ro1_i[rcx] if rcx < _ro1_n else ((_tmp := rdmem((1345152 + (rcx << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rcx = _v1 & 18446744073709551615
                                                            rax = 5678380
                                                            rcx = rcx + 5678380 & 18446744073709551615
                                                            steps += 1
                                                            rip = rcx
                                                        elif rip == 5678450:
                                                            r13 = r13 - 1098 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                            rcx = r14 + rax + 1548011022 & 4294967295
                                                            r9 = r9 & 4294967295 ^ 2918562815
                                                            r10 = r10 & 1542158320
                                                            rax = r10 + r9 + 1470446481 & 4294967295
                                                            rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rax = rax - rdx & 4294967295
                                                            rdx = -(rax + rax & 101402) & 4294967295
                                                            rax = rax + rdx + 1548011021 & 4294967295 ^ 1548011021
                                                            rdx = 13936
                                                            rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                            rcx = rcx >> 16
                                                            rax = f_832
                                                            rcx = rcx ^ 22954
                                                            rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rdi = rdi ^ 1548011021
                                                            rsp = rsp - 8 & 18446744073709551615
                                                            wrmem(rsp, 8, 5678587)
                                                            rax = alloc(rdi)
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5678587
                                                                break
                                                            f_3376 = rax
                                                            steps += 1
                                                            rip = 5689406
                                                        elif rip == 5678587:
                                                            f_3376 = rax
                                                            steps += 1
                                                            rip = 5689406
                                                        else:
                                                            raise KeyError(rip)
                            else:
                                if rip == 5680197:
                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764535 else 0
                                    _a = rdx & 4294967295
                                    cf = 1 if _a < 2608248184 else 0
                                    rsi = 1 if _a ^ 2147483648 < 460764536 else 0
                                    rax = rax + (rax << 1) & 4294967295
                                    rbx = rax + (rsi << 1) + rcx & 4294967295
                                    rcx = rcx + rsi & 4294967295
                                    rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rcx = 5680197
                                    rax = rax + 5680197 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip < 5679261:
                                        if rip == 5679138:
                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764449 else 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248098 else 0
                                            rdi = 1 if _a ^ 2147483648 < 460764450 else 0
                                            rax = (rax << 3) + (rdi << 1) & 4294967295
                                            rsi = rcx - rax & 4294967295
                                            rcx = rcx + rdi & 4294967295
                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rcx = 5679138
                                            rax = rax + 5679138 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        elif rip == 5679195:
                                            rax = 0
                                            rcx = 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248096 else 0
                                            rax = 1 if _a != 2608248096 else 0
                                            rcx = 1 if _a == 2608248096 else 0
                                            rdi = rcx << 2
                                            r15 = rax * 4294965946 - rdi + rsi & 4294967295
                                            rcx = rcx + rsi & 4294967295
                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                            r13 = 1345152
                                            _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rcx = 5679195
                                            rax = rax + 5679195 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        elif rip == 5678982:
                                            rbx = rbx - 1250 & 4294967295
                                            rax = -(r14 + r14 + 2 & 2927651126) & 4294967295
                                            rdx = r14 + rax + 1463825564 & 4294967295
                                            r9 = r9 & 4294967295 ^ 4294434047
                                            r10 = r10 & 4293900784
                                            rax = r10 + r9 + 94575249 & 4294967295
                                            rcx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                            rax = rax - rcx & 4294967295
                                            rcx = -(rax + rax & 101402) & 4294967295
                                            rax = rax + rcx + 1548011021 & 4294967295 ^ 1548011021
                                            rcx = 13936
                                            rdx = (rdx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                            rax = rdx & 65535 ^ 47652
                                            rdx = rdx >> 16 ^ 21166
                                            rsi = f_832
                                            rcx = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rsi + (rax << 2)) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rsi + (rdx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                            rdx = 1548011021
                                            rax = rax ^ 1548011021
                                            rcx = rcx & -256 | rcx & 255 ^ 13
                                            rax = rax << (rcx & 31) & 4294967295
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5688854
                                                break
                                            rcx = rax + rax & 3096022042
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5688863
                                                break
                                            rcx = -rcx & 4294967295
                                            rax = rax + rcx + 1548011021 & 4294967295
                                            steps += 1
                                            rip = 5689238
                                        else:
                                            raise KeyError(rip)
                                    else:
                                        if rip == 5679261:
                                            rax = -(r14 + r14 + 2 & 3833286990) & 4294967295
                                            rax = rax + r14 + 1916643496 & 4294967295
                                            r9 = r9 & 4294967295 ^ 1467347773
                                            r10 = r10 & 2934695536
                                            rcx = r10 + r9 - 1373305773 & 4294967295
                                            rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                            rcx = rcx - rdx & 4294967295
                                            rdx = 13936
                                            rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                            r15 = r15 - 1346 & 4294967295
                                            rcx = rax & 65535
                                            rax = rax >> 16
                                            rdx = f_832
                                            rax = rax ^ 30675
                                            rcx = rcx ^ 9752
                                            rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                            rdx = 1548011021
                                            rax = rax ^ 1548011021
                                            f_212 = f_212 & 18446744069414584320 | rcx
                                            rcx = rcx ^ 1548011021 | rax
                                            rax = -(rcx + rcx & 3096022042) + rcx & 4294967295
                                            rax = rax + 1548011021 & 4294967295
                                            rbx = r15
                                            steps += 1
                                            rip = 5689238
                                        else:
                                            if rip == 5679474:
                                                rbx = rbx - 1156 & 4294967295
                                                rax = -(r14 + r14 + 2 & 3020581338) & 4294967295
                                                rax = rax + r14 + 1510290670 & 4294967295
                                                r9 = r9 & 4294967295 ^ 1830612701
                                                r10 = r10 & 3661225392
                                                rcx = r10 + r9 - 1736570701 & 4294967295
                                                rdx = rcx
                                                rsi = 3597308191
                                                rdx = ((rdx * 3597308191 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                rcx = rcx - rdx & 4294967295
                                                rdi = 13936
                                                rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                rax = rax >> 16
                                                rcx = f_832
                                                rax = rax ^ 24555
                                                rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                f_212 = f_212 & 18446744069414584320 | rax
                                                rcx = rax ^ 1548011021
                                                rdx = rcx * 13000 & 4294967295 ^ 2004610687
                                                rcx = (rcx * 26000 & 4009221360) + rdx - 2004610687 & 4294967295
                                                rdx = rcx
                                                r12 = 3597308191
                                                rdx = ((rdx * 3597308191 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                rcx = rcx - rdx & 4294967295
                                                rdx = rax ^ 3370911861
                                                rax = (rax ^ 1548011059) + rdx & 4294967295
                                                rdx = rax + rax & 1520441052
                                                rax = rax - rdx + 760220526 & 4294967295
                                                rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                rax = rax ^ 3403752415
                                                steps += 1
                                                rip = 5689238
                                            else:
                                                if rip < 5679973:
                                                    if rip == 5679770:
                                                        r13 = 1 if rdx & 4294967295 ^ 2147483648 > 460764507 else 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248156 else 0
                                                        rax = 1 if _a ^ 2147483648 < 460764508 else 0
                                                        r13 = r13 + r13 - rax + rsi & 4294967295
                                                        rsi = rsi + rax & 4294967295
                                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5679770
                                                        rax = rax + 5679770 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    else:
                                                        if rip == 5679827:
                                                            r13 = r13 - 1200 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 2673913094) & 4294967295
                                                            rax = rax + r14 + 1336956548 & 4294967295
                                                            rcx = 7234 + r14 & 4294967295
                                                            rdx = rcx ^ 4288675679
                                                            rcx = (rdx + ((rcx & 4288675679) << 1)) * 13000 + 186642376 & 4294967295
                                                            rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rcx = rcx - rdx & 4294967295
                                                            rdx = 13936
                                                            rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                            rax = rax >> 16
                                                            rcx = rax ^ 1547996243
                                                            f_212 = f_212 & 18446744069414584320 | rcx
                                                            rcx = f_832
                                                            rax = rax ^ 19038
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rcx = f_3528
                                                            rax = rax ^ 1548011021
                                                            rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + rax) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                                            rax = rax ^ 27
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5679973
                                                                break
                                                            rcx = -(rax + rax & 26) & 4294967295
                                                            rax = rax + rcx + 1548011021 & 4294967295
                                                            rbx = r13
                                                            steps += 1
                                                            rip = 5689238
                                                        elif rip == 5679695:
                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764434 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248083 else 0
                                                            rsi = 1 if _a ^ 2147483648 < 460764435 else 0
                                                            rdx = rsi * 4294965906 & 4294967295
                                                            rbx = rax + (rax << 3) + rdx + rcx & 4294967295
                                                            rcx = rcx + rsi & 4294967295
                                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5679695
                                                            rax = rax + 5679695 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5679754:
                                                            cf = 1 if f_3720 & 4294967295 < 1 else 0
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5689230
                                                                break
                                                            rax = 1548011021
                                                            rax = 1548011021 - cf & 4294967295
                                                            steps += 1
                                                            rip = 5689238
                                                        else:
                                                            raise KeyError(rip)
                                                else:
                                                    if rip == 5679999:
                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764466 else 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248115 else 0
                                                        rcx = 1 if _a ^ 2147483648 < 460764467 else 0
                                                        rsi = rcx + (rcx << 1) & 4294967295
                                                        rax = rax + (rax << 2) + rsi & 4294967295
                                                        r13 = rdi - rax & 4294967295
                                                        rdi = rdi + rcx & 4294967295
                                                        rax = (rdi - 4294967296 if rdi & 2147483648 else rdi) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rbx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5679999
                                                        rax = rax + 5679999 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    elif rip == 5680058:
                                                        r13 = r13 - 1303 & 4294967295
                                                        rcx = f_832
                                                        r8 = r8 & 4294967295 ^ 1240665234
                                                        rax = -(r14 + r14 + 2 & 3520281270) & 4294967295
                                                        rax = rax + r14 + 1760140636 & 4294967295
                                                        r9 = r9 & 4294967295 ^ 3858134994
                                                        r10 = r10 & 3421302688
                                                        rdx = r10 + r9 + 530874302 & 4294967295
                                                        rsi = ((rdx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rdx = rdx - rsi & 4294967295
                                                        rsi = 13936
                                                        rax = (rax ^ (_ro0_u[rdx] if rdx < _ro0_n else rdmem((13936 + (rdx << 2)) & 0xffffffffffffffff, 4)))
                                                        rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rax = rax >> 16 ^ 27911
                                                        rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                                        rax = rax & -256 | rax & 255 ^ 22
                                                        rcx = f_3528
                                                        rdx = rdx ^ 1548011021
                                                        wrmem(((rcx + rdx) & 0xffffffffffffffff), 1, (rax & 0xff))
                                                        steps += 1
                                                        rip = 5689406
                                                    elif rip == 5679973:
                                                        rcx = -(rax + rax & 26) & 4294967295
                                                        rax = rax + rcx + 1548011021 & 4294967295
                                                        rbx = r13
                                                        steps += 1
                                                        rip = 5689238
                                                    else:
                                                        raise KeyError(rip)
                else:
                    if rip < 5689326:
                        if rip == 5686985:
                            rbx = rbx - 1149 & 4294967295
                            rax = -(r14 + r14 + 2 & 654416244) & 4294967295
                            rcx = r14 + rax + 327208123 & 4294967295
                            r9 = r9 & 4294967295 ^ 4285995505
                            r10 = r10 & 4277023712
                            rax = r10 + r9 + 103013791 & 4294967295
                            rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                            rax = rax - rdx & 4294967295
                            rdx = 13936
                            rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                            rax = rcx & 65535 ^ 16901
                            rcx = rcx >> 16
                            rdx = rcx ^ 1548013667
                            f_212 = f_212 & 18446744069414584320 | rdx
                            rdx = f_832
                            rcx = rcx ^ 5742
                            rsi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                            rax = rax ^ rsi
                            f_212 = f_212 & 18446744069414584320 | rsi
                            rax = rax ^ 1548011021
                            steps += 1
                            if steps >= max_steps:
                                rip = 5689238
                                break
                            r8 = r8 & 4294967295 ^ 1240665234
                            rcx = 1 if r8 > 1969 else 0
                            _a = r8
                            cf = 1 if _a < 1970 else 0
                            rdx = 1 if _a < 1970 else 0
                            rsi = rdx * 1092 & 4294967295
                            r13 = rcx * 1090 + rsi + rbx & 4294967295
                            rcx = rdx + rbx + 1085 & 4294967295
                            rcx = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                            rdx = 1345152
                            _v1 = (_ro1_i[rcx] if rcx < _ro1_n else ((_tmp := rdmem((1345152 + (rcx << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                            rcx = _v1 & 18446744073709551615
                            rdx = 5689238
                            rcx = rcx + 5689238 & 18446744073709551615
                            steps += 1
                            rip = rcx
                        else:
                            if rip < 5684693:
                                if rip == 5680252:
                                    rbx = rbx - 1107 & 4294967295
                                    r9 = r9 & 4294967295 ^ 3757766591
                                    r10 = (r10 & 3220565872) + r9 & 4294967295
                                    rax = r10 + r10 + 1262485410 & 3096022032
                                    r10 = r10 - rax - 2115713570 & 4294967295 ^ 1548011021
                                    rax = ((r10 * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                    r10 = r10 - rax & 4294967295
                                    rax = -(r14 + r14 + 2 & 2635562052) & 4294967295
                                    rax = rax + r14 + 1317781027 & 4294967295
                                    rcx = 13936
                                    rax = (rax ^ (_ro0_u[r10] if r10 < _ro0_n else rdmem((13936 + (r10 << 2)) & 0xffffffffffffffff, 4)))
                                    rcx = f_832
                                    rdx = rax & 65535
                                    rax = rax >> 16 ^ 19301
                                    rdx = rdx ^ 12445
                                    rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rdx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                    rsi = 1548011021
                                    rdx = rdx ^ 1548011021
                                    rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                    rax = (rax ^ 1548011021) * rdx & 4294967295
                                    steps += 1
                                    if steps >= max_steps:
                                        rip = 5688854
                                        break
                                    rcx = rax + rax & 3096022042
                                    steps += 1
                                    if steps >= max_steps:
                                        rip = 5688863
                                        break
                                    rcx = -rcx & 4294967295
                                    rax = rax + rcx + 1548011021 & 4294967295
                                    steps += 1
                                    rip = 5689238
                                else:
                                    if rip < 5681091:
                                        if rip == 5680596:
                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764500 else 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248149 else 0
                                            rsi = 1 if _a ^ 2147483648 < 460764501 else 0
                                            rdx = rsi << 4 & 4294967295
                                            rbx = rax + (rax << 3) + rdx + rcx & 4294967295
                                            rcx = rcx + rsi & 4294967295
                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rcx = 5680596
                                            rax = rax + 5680596 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        else:
                                            if rip == 5680654:
                                                rbx = rbx - 1231 & 4294967295
                                                rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                rax = rax + r14 + 1548011022 & 4294967295
                                                rcx = 7234 + r14 & 4294967295
                                                rdx = rcx ^ 4267442127
                                                rcx = rdx + ((rcx & 4267442127) << 1) & 4294967295
                                                rcx = rcx * 13000 + 1344911432 & 4294967295
                                                rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                rcx = rcx - rdx & 4294967295
                                                rdx = 13936
                                                rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                rcx = (rax ^ 1) << 29 & 4294967295
                                                rdx = (rax & 4294967294) << 30 & 4294967295
                                                rcx = rcx + rdx + 1397173068 & 4294967295
                                                rax = rax >> 3
                                                rcx = rcx ^ 1397173068
                                                rdx = rax ^ 186673653 | rcx
                                                rcx = rdx + rdx & 1093479204
                                                rdx = rdx - rcx + 546739602 & 4294967295
                                                rcx = rdx << 3 & 4294967232
                                                rdx = (rdx >> 3 | rax << 29) & 4294967295 ^ 2752697010
                                                rax = -(rdx + rdx & 2240050038) + rdx & 4294967295
                                                rax = (rax + 1120025019 & 4294967295) >> 26
                                                rcx = rcx ^ 78949504
                                                rdx = -(rcx + rcx & 3096022016) & 4294967295
                                                rcx = rcx + rdx + 1548011021 & 4294967295 ^ 1548011021 | rax
                                                rax = rcx ^ 16
                                                rcx = rcx + rcx & 3096022042
                                                rax = rax - rcx + 1548011021 & 4294967295
                                                rcx = rax & 65535
                                                rax = rax >> 16
                                                rdx = rax ^ 1547999968
                                                f_212 = f_212 & 18446744069414584320 | rdx
                                                rdx = f_832
                                                rax = rax ^ 23789
                                                rcx = rcx ^ 19365
                                                rsi = -(rcx + rcx & 5912) & 4294967295
                                                rcx = rcx + rsi + 711199628 & 4294967295 ^ 249824158
                                                rsi = -(rcx + rcx & 151449736) & 4294967295
                                                rcx = rcx + rsi + 346257476 & 4294967295 ^ 807664357
                                                rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                rdx = 1548011021
                                                rax = rax ^ 1548011021
                                                f_212 = f_212 & 18446744069414584320 | rcx
                                                rcx = (rcx ^ 1548011021) & rax
                                                rax = -(rcx + rcx & 3096022042) + rcx & 4294967295
                                                rax = rax + 1548011021 & 4294967295
                                                steps += 1
                                                rip = 5689238
                                            else:
                                                if rip == 5681039:
                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764457 else 0
                                                    _a = rdx & 4294967295
                                                    cf = 1 if _a < 2608248106 else 0
                                                    rsi = 1 if _a ^ 2147483648 < 460764458 else 0
                                                    rax = rax + (rsi << 2) & 4294967295
                                                    rbx = rcx - rax & 4294967295
                                                    rcx = rcx + rsi & 4294967295
                                                    rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                    rax = _v1 & 18446744073709551615
                                                    rcx = 5681039
                                                    rax = rax + 5681039 & 18446744073709551615
                                                    steps += 1
                                                    rip = rax
                                                else:
                                                    if rip == 5680408:
                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764427 else 0
                                                        _a = rdx & 4294967295
                                                        cf = 1 if _a < 2608248076 else 0
                                                        rcx = 1 if _a ^ 2147483648 < 460764428 else 0
                                                        rdx = rcx + rcx & 4294967295
                                                        r13 = rdx + (rdx << 1) - rax + rsi & 4294967295
                                                        rcx = rcx + rsi & 4294967295
                                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                        rax = _v1 & 18446744073709551615
                                                        rcx = 5680408
                                                        rax = rax + 5680408 & 18446744073709551615
                                                        steps += 1
                                                        rip = rax
                                                    elif rip == 5680467:
                                                        r13 = r13 - 1422 & 4294967295
                                                        r9 = r9 & 4294967295 ^ 2147483542
                                                        r10 = r10 & 4294967072
                                                        rax = r10 + r9 - 2053441542 & 4294967295
                                                        rcx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rax = rax - rcx & 4294967295
                                                        rcx = -(r14 + r14 + 2 & 3914556710) & 4294967295
                                                        rcx = rcx + r14 + 1957278356 & 4294967295
                                                        rdx = 13936
                                                        rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                        rcx = rcx >> 16 ^ 28999
                                                        rax = f_832
                                                        rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rdi = rdi ^ 1548011021
                                                        rsp = rsp - 8 & 18446744073709551615
                                                        wrmem(rsp, 8, 5680581)
                                                        rax = alloc(rdi)
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5680581
                                                            break
                                                        f_3600 = rax
                                                        steps += 1
                                                        rip = 5689406
                                                    elif rip == 5680581:
                                                        f_3600 = rax
                                                        steps += 1
                                                        rip = 5689406
                                                    else:
                                                        raise KeyError(rip)
                                    else:
                                        if rip == 5683839:
                                            r13 = r13 - 1376 & 4294967295
                                            rcx = -(r14 + r14 + 2 & 3057112214) & 4294967295
                                            rcx = rcx + r14 + 1528556108 & 4294967295
                                            r11 = r11 & 4294967295 ^ rcx
                                            rcx = rcx ^ 4259797533
                                            rdx = -(rcx + rcx - 1308188844 & 3492066788) & 4294967295
                                            rcx = rcx + rdx - 1055544676 & 4294967295 ^ r11 ^ 2427619659
                                            rdx = -(rcx + rcx - 1308188846 & 3096022042) & 4294967295
                                            rcx = rcx + rdx - 1253567050 & 4294967295
                                            r9 = r9 & 4294967295 ^ 888667127
                                            r10 = (r10 & 1777334240) + r9 & 4294967295
                                            rdx = r10 + r10 - 1589250254 & 3096022032
                                            r10 = r10 - rdx + 753385894 & 4294967295 ^ 1548011021
                                            rdx = ((r10 * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                            r10 = r10 - rdx & 4294967295
                                            rax = 13936
                                            rcx = (rcx ^ (_ro0_u[r10] if r10 < _ro0_n else rdmem((13936 + (r10 << 2)) & 0xffffffffffffffff, 4)))
                                            rax = rcx & 65535 ^ 1819
                                            rdx = f_832
                                            rcx = rcx >> 16 ^ 169
                                            rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                            _a = rcx
                                            _b = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                            rsi = 1 if _a == _b else 0
                                            rsi = rsi ^ 1548011021
                                            r8 = r8 & 4294967295 ^ 1240665234
                                            _ma = rdx + (r8 << 2) & 18446744073709551615
                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                vreg[(_ma - 1075838976) >> 2] = rsi
                                            else:
                                                wrmem(_ma, 4, rsi)
                                            steps += 1
                                            rip = 5689406
                                        else:
                                            if rip == 5684386:
                                                rax = 1 + r14 & 4294967295
                                                r10 = rax ^ 4126652655
                                                rax = rax & 4126652655
                                                rcx = r14 * 6500 & 4294967295 ^ 1035632639
                                                r9 = (r9 & 2071265272) + rcx & 4294967295
                                                rcx = r9 + r9 - 1977223278 & 3096022040
                                                r9 = r9 - rcx & 4294967295
                                                rcx = 559399382 + r9 & 4294967295
                                                f_212 = f_212 & 18446744069414584320 | rcx
                                                rcx = (rcx << 2 & 4294967295 ^ 2397890504) + 4 & 4294967295
                                                rsi = rcx ^ 3213746175
                                                rcx = rcx & 1066262524
                                                rdi = r9 + r9 + 1118798764 & 4294967295 ^ 3096022042
                                                rdx = -(rdi + rdi & 3096022040) + rdi & 4294967295
                                                rdx = rdx + 1548011021 & 4294967295 ^ 1548011021
                                                rdi = rdx
                                                rax = r10 + (rax << 1) + rdx + 168314641 & 4294967295
                                                rcx = rsi + (rcx << 1) + rdx & 4294967295
                                                rdx = ((rdx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                rdi = rdi - rdx & 4294967295
                                                rdx = rax ^ 1600055007
                                                rax = rax & 3747538655
                                                rcx = rcx + rdx & 4294967295
                                                rdx = rcx + (rax << 1) & 4294967295
                                                rax = rcx + (rax << 1) - 518833886 & 4294967295
                                                rcx = rdx + rdx - 1037667772 & 3214404336
                                                rax = rax - rcx + 1607202168 & 4294967295
                                                rcx = 13936
                                                rax = (rax ^ (_ro0_u[rdi] if rdi < _ro0_n else rdmem((13936 + (rdi << 2)) & 0xffffffffffffffff, 4)))
                                                rbx = rbx - 1252 & 4294967295
                                                rcx = rax & 65535 ^ 31687
                                                rax = rax >> 16 ^ 23077
                                                rdx = f_832
                                                rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                rsi = 1548011021
                                                rax = rax ^ 1548011021
                                                rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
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
                                                rip = 5689238
                                            else:
                                                if rip < 5682103:
                                                    if rip == 5681091:
                                                        rbx = rbx - 1329 & 4294967295
                                                        rax = -(r14 + r14 + 2 & 3254105130) & 4294967295
                                                        rax = rax + r14 + 1627052566 & 4294967295
                                                        rcx = 7234 + r14 & 4294967295
                                                        rdx = rcx ^ 2147480509
                                                        rcx = rdx + ((rcx & 4294964157) << 1) & 4294967295
                                                        rsi = (rax ^ 4294967292) << 26 & 4294967295
                                                        rdx = (rax & 1) << 27 & 4294967295
                                                        rsi = rsi - rdx + 81873846 & 4294967295
                                                        rax = rax >> 6
                                                        rcx = rcx * 13000 + 40807000 & 4294967295
                                                        rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rcx = rcx - rdx & 4294967295
                                                        rsi = rsi ^ 81873846
                                                        rdx = rax ^ 15197782 | rsi
                                                        rsi = rdx + rdx & 13653430
                                                        rdx = rdx - rsi + 6826715 & 4294967295
                                                        rax = rax << 14 & 4294967295 ^ 4187324416
                                                        rsi = -(rax + rax & 1871511552) & 4294967295
                                                        rax = rax + rsi + 935761587 & 4294967295
                                                        rdx = rdx >> 18
                                                        rax = rax ^ 922746880
                                                        rdx = rdx ^ 26
                                                        rdx = (rdx << 24 | rax >> 8) & 4294967295
                                                        rax = 13936
                                                        rdx = (rdx ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                        rdx = rdx >> 16
                                                        rax = f_832
                                                        rdx = rdx ^ 23789
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rdx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        f_212 = f_212 & 18446744069414584320 | rax
                                                        r9 = f_3456
                                                        rax = rax ^ 1548011021
                                                        rcx = r9 + rax & 18446744073709551615
                                                        rsi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := 7412368) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rdi = rdmem(7409768, 8)
                                                        rsi = rsi & 254629208
                                                        r10 = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdi + rsi) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        r11 = r10 + rcx + 254629210 & 4294967295
                                                        rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := 7409832) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rsi = 2453762273
                                                        rdx = rdx ^ 2453762273
                                                        r11 = r11 & rdx
                                                        rsi = rdmem(7412376, 8)
                                                        rdi = 8101686539900007000
                                                        rsi = rsi ^ 8101686539900007000
                                                        rdi = r10 + rcx + 254629212 & 4294967295 & rdx
                                                        rdx = rcx << 5 & 4294967295
                                                        rcx = rcx - rdx & 4294967295
                                                        rcx = ((rcx & -0x100) | ((rcx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((r9 + rax) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                        rcx = ((rcx & -0x100) | ((rcx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rsi + r11) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                        rcx = ((rcx & -0x100) | ((rcx & 0xff) ^ ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rsi + rdi) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))))
                                                        rcx = rcx & -256 | rcx & 255 ^ 187
                                                        rax = rcx & 255
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5685324
                                                            break
                                                        rcx = rax + rax & 26
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5688863
                                                            break
                                                        rcx = -rcx & 4294967295
                                                        rax = rax + rcx + 1548011021 & 4294967295
                                                        steps += 1
                                                        rip = 5689238
                                                    else:
                                                        if rip == 5681441:
                                                            rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764528 else 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248177 else 0
                                                            rsi = 1 if _a ^ 2147483648 < 460764529 else 0
                                                            rax = rax + (rax << 2) & 4294967295
                                                            rbx = rax + (rsi << 1) + rcx & 4294967295
                                                            rcx = rcx + rsi & 4294967295
                                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5681441
                                                            rax = rax + 5681441 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        else:
                                                            if rip == 5682042:
                                                                rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764514 else 0
                                                                _a = rdx & 4294967295
                                                                cf = 1 if _a < 2608248163 else 0
                                                                rcx = 1 if _a ^ 2147483648 < 460764515 else 0
                                                                rdx = (rcx << 4) - rcx - rcx & 4294967295
                                                                r13 = rdx + (rax << 3) + rsi & 4294967295
                                                                rsi = rsi + rcx & 4294967295
                                                                rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                                _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                rax = _v1 & 18446744073709551615
                                                                rcx = 5682042
                                                                rax = rax + 5682042 & 18446744073709551615
                                                                steps += 1
                                                                rip = rax
                                                            else:
                                                                if rip == 5681644:
                                                                    rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764441 else 0
                                                                    _a = rdx & 4294967295
                                                                    cf = 1 if _a < 2608248090 else 0
                                                                    rcx = 1 if _a ^ 2147483648 < 460764442 else 0
                                                                    rax = rax * 4294965923 & 4294967295
                                                                    rbx = rax + (rcx << 3) + rsi & 4294967295
                                                                    rsi = rsi + rcx & 4294967295
                                                                    rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                                    _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdi + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                    rax = _v1 & 18446744073709551615
                                                                    rcx = 5681644
                                                                    rax = rax + 5681644 & 18446744073709551615
                                                                    steps += 1
                                                                    rip = rax
                                                                elif rip == 5681699:
                                                                    rbx = rbx - 1381 & 4294967295
                                                                    rcx = 1 + r14 & 4294967295
                                                                    _v = rcx
                                                                    rcx = (_v << 6 | _v >> 26) & 4294967295
                                                                    rax = rcx >> 13
                                                                    rdx = rcx >> 12 & 239640
                                                                    rax = rax - rdx + 1660539916 & 4294967295
                                                                    rdx = rcx << 19 & 4294967295
                                                                    rsi = rcx << 20 & 3095396352
                                                                    rdx = rdx - rsi + 1548011021 & 4294967295 ^ 1548011021
                                                                    rax = rax ^ 1660539916 | rdx
                                                                    rdx = rax + rax & 28666490
                                                                    rax = rax - rdx << 7 & 4294967295
                                                                    rdx = rcx >> 6
                                                                    rcx = rcx >> 5 & 82
                                                                    rdx = rdx - rcx + 41 & 127 ^ 89
                                                                    rcx = -(rdx + rdx & 40) + rdx & 4294967295
                                                                    rcx = rcx + 57960340 & 4294967295 ^ 208676724
                                                                    rdx = -(rcx + rcx & 436749912) & 4294967295
                                                                    rcx = rcx + rdx + 2104959788 & 4294967295
                                                                    rax = rax + 1834655360 & 4294967295 ^ 1834655360
                                                                    rdx = -(rax + rax & 1768357888) & 4294967295
                                                                    rax = rax + rdx + 884178962 & 4294967295 ^ 884178962
                                                                    rcx = rcx ^ 1920164796 | rax
                                                                    rax = -(rcx + rcx & 3931268806) + rcx & 4294967295
                                                                    rax = rax + 1965634403 & 4294967295
                                                                    rcx = rax ^ 1965634403
                                                                    rdx = rcx * 13000 & 4294967295 ^ 3194150335
                                                                    rcx = (rcx * 26000 & 2093333360) + rdx & 4294967295
                                                                    rdx = rcx + rcx - 1905275374 & 3096022032
                                                                    rcx = rcx - rdx - 1552110314 & 4294967295 ^ 1548011021
                                                                    rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                    rcx = rcx - rdx & 4294967295
                                                                    rdx = 13936
                                                                    rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                                    rax = rax >> 16 ^ 28871
                                                                    rcx = f_832
                                                                    rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                    rdi = rdi ^ 1548011021
                                                                    rsp = rsp - 8 & 18446744073709551615
                                                                    wrmem(rsp, 8, 5682029)
                                                                    rax = alloc(rdi)
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5682029
                                                                        break
                                                                    f_3752 = rax
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5690026
                                                                        break
                                                                    r13 = rbx & 4294967295
                                                                    steps += 1
                                                                    rip = 5689406
                                                                elif rip == 5682029:
                                                                    f_3752 = rax
                                                                    steps += 1
                                                                    if steps >= max_steps:
                                                                        rip = 5690026
                                                                        break
                                                                    r13 = rbx & 4294967295
                                                                    steps += 1
                                                                    rip = 5689406
                                                                else:
                                                                    raise KeyError(rip)
                                                else:
                                                    if rip < 5683159:
                                                        if rip == 5682376:
                                                            rbx = rbx - 1257 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 4164265074) & 4294967295
                                                            rax = rax + r14 + 2082132538 & 4294967295
                                                            rcx = -(r14 + r14 + 14468 & 3096022042) & 4294967295
                                                            rcx = rcx + r14 + 1548018255 & 4294967295 ^ 1548011021
                                                            rdx = rcx * 13000 & 4294967295
                                                            rcx = rcx * 26000 & 3096022032
                                                            rdx = rdx - rcx + 1548011021 & 4294967295 ^ 1548011021
                                                            rcx = ((rdx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rdx = rdx - rcx & 4294967295
                                                            rcx = 13936
                                                            rax = (rax ^ (_ro0_u[rdx] if rdx < _ro0_n else rdmem((13936 + (rdx << 2)) & 0xffffffffffffffff, 4)))
                                                            rax = rax >> 16
                                                            rcx = rax ^ 1548009465
                                                            f_212 = f_212 & 18446744069414584320 | rcx
                                                            rcx = f_832
                                                            rax = rax ^ 31220
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rcx = f_3352
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5688323
                                                                break
                                                            rax = rax ^ 1548011021
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            steps += 1
                                                            rip = 5689238
                                                        else:
                                                            if rip == 5682103:
                                                                r13 = r13 - 1185 & 4294967295
                                                                rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                rcx = r14 + rax + 1548011022 & 4294967295
                                                                rax = f_832
                                                                r8 = r8 & 4294967295 ^ 1240665234
                                                                rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                r9 = r9 & 4294967295 ^ 1526681844
                                                                r10 = r10 & 3053363680
                                                                rsi = r10 + r9 - 1432639844 & 4294967295
                                                                rdi = ((rsi * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                rsi = rsi - rdi & 4294967295
                                                                rdi = 13936
                                                                rcx = (rcx ^ (_ro0_u[rsi] if rsi < _ro0_n else rdmem((13936 + (rsi << 2)) & 0xffffffffffffffff, 4)))
                                                                rcx = rcx >> 16 ^ 22954
                                                                rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                rcx = f_3592
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5685965
                                                                    break
                                                                rdx = rdx ^ 1548011021
                                                                _ma = rcx + (rdx << 2) & 18446744073709551615
                                                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                    vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                else:
                                                                    wrmem(_ma, 4, (rax & 0xffffffff))
                                                                steps += 1
                                                                rip = 5689406
                                                            else:
                                                                if rip < 5682361:
                                                                    if rip == 5682231:
                                                                        rcx = 1 if rdx & 4294967295 ^ 2147483648 > 460764486 else 0
                                                                        _a = rdx & 4294967295
                                                                        cf = 1 if _a < 2608248135 else 0
                                                                        rsi = 1 if _a ^ 2147483648 < 460764487 else 0
                                                                        rdx = rsi * 4294966026 & 4294967295
                                                                        rbx = rdx + (rcx << 3) + rax & 4294967295
                                                                        rax = rax + rsi & 4294967295
                                                                        rax = rax - 4294967296 if rax & 2147483648 else rax
                                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v1 & 18446744073709551615
                                                                        rcx = 5682231
                                                                        rax = rax + 5682231 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5682305:
                                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764542 else 0
                                                                        _a = rdx & 4294967295
                                                                        cf = 1 if _a < 2608248191 else 0
                                                                        rcx = 1 if _a ^ 2147483648 < 460764543 else 0
                                                                        rdi = rcx * 4294966243 & 4294967295
                                                                        rbx = rdi + (rax << 2) + rsi & 4294967295
                                                                        rsi = rsi + rcx & 4294967295
                                                                        rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v1 & 18446744073709551615
                                                                        rcx = 5682305
                                                                        rax = rax + 5682305 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5682289:
                                                                        cf = 1 if f_3512 & 4294967295 < 1 else 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5689230
                                                                            break
                                                                        rax = 1548011021
                                                                        rax = 1548011021 - cf & 4294967295
                                                                        steps += 1
                                                                        rip = 5689238
                                                                    else:
                                                                        raise KeyError(rip)
                                                                else:
                                                                    if rip < 5682814:
                                                                        if rip == 5682361:
                                                                            cf = 1 if f_3752 & 4294967295 < 1 else 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5689230
                                                                                break
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5689238
                                                                        elif rip == 5682544:
                                                                            rbx = rbx - 1354 & 4294967295
                                                                            rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                            rax = rax + r14 + 1548011022 & 4294967295
                                                                            r9 = r9 & 4294967295 ^ 2649747965
                                                                            r10 = r10 & 1004528624
                                                                            rcx = r10 + r9 + 1739261331 & 4294967295
                                                                            rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                            rcx = rcx - rdx & 4294967295
                                                                            rdx = 13936
                                                                            rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                                            rax = rax >> 16 ^ 22954
                                                                            rcx = f_832
                                                                            rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                            rdi = rdi ^ 1548011021
                                                                            rsp = rsp - 8 & 18446744073709551615
                                                                            wrmem(rsp, 8, 5682655)
                                                                            rax = alloc(rdi)
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5682655
                                                                                break
                                                                            f_3408 = rax
                                                                            r13 = rbx & 4294967295
                                                                            steps += 1
                                                                            rip = 5689406
                                                                        elif rip == 5682655:
                                                                            f_3408 = rax
                                                                            r13 = rbx & 4294967295
                                                                            steps += 1
                                                                            rip = 5689406
                                                                        else:
                                                                            raise KeyError(rip)
                                                                    else:
                                                                        if rip < 5683005:
                                                                            if rip == 5682814:
                                                                                rbx = rbx - 1406 & 4294967295
                                                                                rax = -(r14 + r14 + 2 & 1698340192) & 4294967295
                                                                                rcx = r14 + rax + 849170097 & 4294967295
                                                                                r9 = r9 & 4294967295 ^ 4243054394
                                                                                r10 = r10 & 4191141488
                                                                                rdx = r9 + r10 & 4294967295
                                                                                rax = rdx + rdx + 291909804 & 3096022032
                                                                                rdx = rdx - rax + 1693965923 & 4294967295
                                                                                rax = r9 + r10 + 145915779 & 4294967295
                                                                                rsi = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                                rax = rax - rsi & 4294967295
                                                                                rsi = -(rax + rax & 101402) & 4294967295
                                                                                rax = rax + rsi + 1548011021 & 4294967295
                                                                                rsi = rdx ^ 1548011021
                                                                                rax = rdx if rsi <= 39122 else rax
                                                                                rax = rax ^ 1548011021
                                                                                rdx = 13936
                                                                                rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                                                rcx = rcx >> 16
                                                                                rax = f_832
                                                                                rcx = rcx ^ 14195
                                                                                rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                                rdi = rdi ^ 1548011021
                                                                                rsp = rsp - 8 & 18446744073709551615
                                                                                wrmem(rsp, 8, 5682992)
                                                                                rax = alloc(rdi)
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5682992
                                                                                    break
                                                                                f_3352 = rax
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5690026
                                                                                    break
                                                                                r13 = rbx & 4294967295
                                                                                steps += 1
                                                                                rip = 5689406
                                                                            elif rip == 5682992:
                                                                                f_3352 = rax
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5690026
                                                                                    break
                                                                                r13 = rbx & 4294967295
                                                                                steps += 1
                                                                                rip = 5689406
                                                                            else:
                                                                                raise KeyError(rip)
                                                                        else:
                                                                            if rip == 5683005:
                                                                                r13 = r13 - 1211 & 4294967295
                                                                                rax = -(r14 + r14 + 2 & 2047060044) & 4294967295
                                                                                rcx = r14 + rax + 1023530023 & 4294967295
                                                                                r9 = r9 & 4294967295 ^ 2952654590
                                                                                r10 = (r10 & 1610341872) + r9 & 4294967295
                                                                                rax = r10 + r10 - 1422257884 & 3096022032
                                                                                r10 = r10 - rax - 1310601569 & 4294967295 ^ 1548011021
                                                                                rax = ((r10 * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                                r10 = r10 - rax & 4294967295
                                                                                rax = 13936
                                                                                rcx = (rcx ^ (_ro0_u[r10] if r10 < _ro0_n else rdmem((13936 + (r10 << 2)) & 0xffffffffffffffff, 4)))
                                                                                rcx = rcx >> 16 ^ 14575
                                                                                rax = f_832
                                                                                rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                                rdi = rdi ^ 1548011021
                                                                                rsp = rsp - 8 & 18446744073709551615
                                                                                wrmem(rsp, 8, 5683146)
                                                                                rax = alloc(rdi)
                                                                                steps += 1
                                                                                if steps >= max_steps:
                                                                                    rip = 5683146
                                                                                    break
                                                                                f_3400 = rax
                                                                                steps += 1
                                                                                rip = 5689406
                                                                            elif rip == 5683146:
                                                                                f_3400 = rax
                                                                                steps += 1
                                                                                rip = 5689406
                                                                            else:
                                                                                raise KeyError(rip)
                                                    else:
                                                        if rip == 5683159:
                                                            r13 = r13 - 1316 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 3638154792) & 4294967295
                                                            rcx = r14 + rax + 1819077397 & 4294967295
                                                            r9 = r9 & 4294967295 ^ 4159623167
                                                            r10 = r10 & 4024279024
                                                            rax = r10 + r9 + 229386129 & 4294967295
                                                            rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rax = rax - rdx & 4294967295
                                                            rdx = 13936
                                                            rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                            rax = f_832
                                                            r8 = r8 & 4294967295 ^ 1240665234
                                                            rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rcx = rcx >> 16 ^ 27010
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            f_212 = f_212 & 18446744069414584320 | rax
                                                            rcx = f_3376
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5685965
                                                                break
                                                            rdx = rdx ^ 1548011021
                                                            _ma = rcx + (rdx << 2) & 18446744073709551615
                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                            else:
                                                                wrmem(_ma, 4, (rax & 0xffffffff))
                                                            steps += 1
                                                            rip = 5689406
                                                        else:
                                                            if rip == 5684234:
                                                                rbx = rbx - 1087 & 4294967295
                                                                rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                rcx = r14 + rax + 1548011022 & 4294967295
                                                                r9 = r9 & 4294967295 ^ 2681978878
                                                                r10 = r10 & 1068990448
                                                                rax = r10 + r9 + 1707030418 & 4294967295
                                                                rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                rax = rax - rdx & 4294967295
                                                                rdx = f_832
                                                                r8 = r8 & 4294967295 ^ 1240665234
                                                                rsi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                rdi = 13936
                                                                rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                                rcx = rcx >> 16 ^ 22954
                                                                rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                rcx = f_3640
                                                                rsi = rsi ^ 1548011021
                                                                _ma = rcx + (rsi << 2) & 18446744073709551615
                                                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                    vreg[(_ma - 1075838976) >> 2] = rax
                                                                else:
                                                                    wrmem(_ma, 4, rax)
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5690026
                                                                    break
                                                                r13 = rbx & 4294967295
                                                                steps += 1
                                                                rip = 5689406
                                                            else:
                                                                if rip == 5683612:
                                                                    rbx = rbx - 1134 & 4294967295
                                                                    rax = -(r14 + r14 + 14468 & 3096022042) & 4294967295
                                                                    rax = rax + r14 + 1548018255 & 4294967295 ^ 1548011021
                                                                    rcx = rax * 13000 & 4294967295 ^ 2094774183
                                                                    rax = rax * 26000 & 4189548352
                                                                    rcx = rcx + rax - 2094774183 & 4294967295
                                                                    rax = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                    rcx = rcx - rax & 4294967295
                                                                    rax = -(r14 + r14 + 2 & 954057436) & 4294967295
                                                                    rax = rax + r14 + 477028719 & 4294967295
                                                                    rdx = 13936
                                                                    rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                                    rcx = rax & 65535 ^ 34134
                                                                    rdx = -(rcx + rcx & 71252) & 4294967295
                                                                    rcx = rcx + rdx - 1873966294 & 4294967295 ^ 944728363
                                                                    rdx = -(rcx + rcx & 1342711814) & 4294967295
                                                                    rcx = rcx + rdx - 394521597 & 4294967295
                                                                    rdx = f_832
                                                                    rcx = rcx ^ 1082006661
                                                                    rax = rax >> 16 ^ 6528
                                                                    _a = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                    rax = rax & -256 | (1 if _a != 1548011021 else 0)
                                                                    _a = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                    rcx = rcx & -256 | (1 if _a != 1548011021 else 0)
                                                                    rcx = rcx & -256 | rcx & 255 & (rax & 255)
                                                                    rax = rcx & 255 ^ 1548011021
                                                                    steps += 1
                                                                    rip = 5689238
                                                                else:
                                                                    if rip == 5684079:
                                                                        r13 = r13 - 1180 & 4294967295
                                                                        rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011022 & 4294967295
                                                                        rax = f_832
                                                                        r8 = r8 & 4294967295 ^ 1240665234
                                                                        rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                        r9 = r9 & 4294967295 ^ 398215103
                                                                        r10 = r10 & 796430192
                                                                        rsi = r10 + r9 - 304173103 & 4294967295
                                                                        rdi = ((rsi * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                        rsi = rsi - rdi & 4294967295
                                                                        rdi = 13936
                                                                        rcx = (rcx ^ (_ro0_u[rsi] if rsi < _ro0_n else rdmem((13936 + (rsi << 2)) & 0xffffffffffffffff, 4)))
                                                                        rcx = rcx >> 16 ^ 22954
                                                                        rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                                                        rdx = rdx ^ 1548011021
                                                                        rax = rax & -256 | rax & 255 ^ 13
                                                                        rcx = f_408
                                                                        wrmem(((rcx + rdx) & 0xffffffffffffffff), 1, (rax & 0xff))
                                                                        steps += 1
                                                                        rip = 5689406
                                                                    else:
                                                                        if rip == 5683389:
                                                                            cf = 1 if f_3584 & 4294967295 < 1 else 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5689230
                                                                                break
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5689238
                                                                        elif rip == 5684219:
                                                                            cf = 1 if f_3360 & 4294967295 < 1 else 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5689230
                                                                                break
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5689238
                                                                        elif rip == 5684370:
                                                                            cf = 1 if f_3400 & 4294967295 < 1 else 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5689230
                                                                                break
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5689238
                                                                        else:
                                                                            raise KeyError(rip)
                            else:
                                if rip == 5685610:
                                    rcx = rcx - 138 & 4294967295
                                    rdx = f_832
                                    rsi = r14 + r14 + 2 & 4294967295
                                    rbx = rcx
                                    steps += 1
                                    rip = 5686427
                                else:
                                    if rip == 5686427:
                                        rbx = rbx - 1297 & 4294967295
                                        r9 = r9 & 4294967295 ^ 1572825079
                                        r10 = r10 & 3145650144
                                        rsi = rsi & 2138520544
                                        rcx = r14 - rsi + 1069260273 & 4294967295
                                        rax = r10 + r9 - 1478783079 & 4294967295
                                        rsi = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                        rax = rax - rsi & 4294967295
                                        rsi = 13936
                                        rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                        rax = rcx & 65535 ^ 4943
                                        rcx = rcx >> 16 ^ 14933
                                        rsi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                        rdi = 1548011021
                                        rsi = rsi ^ 1548011021
                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                        rax = (rax ^ 1548011021) + rsi & 4294967295
                                        rcx = rax + rax & 3096022042
                                        rax = rax - rcx + 1548011021 & 4294967295
                                        steps += 1
                                        rip = 5689238
                                    else:
                                        if rip < 5686691:
                                            if rip == 5685161:
                                                rcx = -(r14 + r14 + 2 & 3256442080) & 4294967295
                                                rcx = rcx + r14 + 1628221041 & 4294967295
                                                r9 = r9 & 4294967295 ^ 3623861726
                                                r10 = r10 & 2952756144
                                                rax = r10 + r9 + 765147570 & 4294967295
                                                rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                rax = rax - rdx & 4294967295
                                                rdx = -(rax + rax & 101402) & 4294967295
                                                rax = rax + rdx + 1548011021 & 4294967295 ^ 1548011021
                                                rdx = 13936
                                                rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                rcx = rcx >> 16 ^ 25826
                                                rax = f_832
                                                rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                rcx = rax ^ 1548011036
                                                rax = rax & -256 | rax & 255 ^ 145
                                                rdx = 903104
                                                rax = ((rax & -0x100) | (((rax & 0xff) + ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rcx + rdx) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))) & 0xff))
                                                rbx = rbx - 1209 & 4294967295
                                                rax = rax & -256 | (rax & 255) + 225 & 255
                                                rcx = rax + rax & 4294967295
                                                rcx = rcx & -256 | rcx & 176
                                                rax = rax & -256 | (rax & 255) - (rcx & 255) & 255
                                                rax = rax & -256 | (rax & 255) + 88 & 255
                                                rax = (rax & -256 | rax & 255 ^ 149) & 255
                                                steps += 1
                                                if steps >= max_steps:
                                                    rip = 5685324
                                                    break
                                                rcx = rax + rax & 26
                                                steps += 1
                                                if steps >= max_steps:
                                                    rip = 5688863
                                                    break
                                                rcx = -rcx & 4294967295
                                                rax = rax + rcx + 1548011021 & 4294967295
                                                steps += 1
                                                rip = 5689238
                                            else:
                                                if rip < 5685324:
                                                    if rip == 5684693:
                                                        r13 = r13 - 1366 & 4294967295
                                                        rcx = f_832
                                                        r9 = r9 & 4294967295 ^ 1068491257
                                                        r10 = r10 & 2136982512
                                                        rax = r10 + r9 - 974449257 & 4294967295
                                                        rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rax = rax - rdx & 4294967295
                                                        rdx = -(r14 + r14 + 2 & 294964072) & 4294967295
                                                        rdx = rdx + r14 + 147482037 & 4294967295
                                                        rsi = 13936
                                                        rdx = (rdx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                        r8 = r8 & 4294967295 ^ 1240665234
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rdx = rdx >> 16 ^ 3364
                                                        rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rdx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        f_212 = f_212 & 18446744069414584320 | rcx
                                                        rdx = f_3400
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5684819
                                                            break
                                                        rax = rax ^ 1548011021
                                                        _ma = rdx + (rax << 2) & 18446744073709551615
                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                            vreg[(_ma - 1075838976) >> 2] = (rcx & 0xffffffff)
                                                        else:
                                                            wrmem(_ma, 4, (rcx & 0xffffffff))
                                                        steps += 1
                                                        rip = 5689406
                                                    else:
                                                        if rip == 5684835:
                                                            r13 = r13 - 1159 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 4231563234) & 4294967295
                                                            rax = rax + r14 + 2115781618 & 4294967295
                                                            r9 = r9 & 4294967295 ^ 3221175263
                                                            r10 = r10 & 2147383216
                                                            rcx = r10 + r9 + 1167834033 & 4294967295
                                                            rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rcx = rcx - rdx & 4294967295
                                                            rdx = 13936
                                                            rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                            rcx = rax ^ 666241859
                                                            f_212 = f_212 & 18446744069414584320 | rcx
                                                            rax = rax >> 16 ^ 31730
                                                            rcx = f_832
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            f_212 = f_212 & 18446744069414584320 | rax
                                                            r8 = r8 & 4294967295 ^ 1240665234
                                                            rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rdx = f_3648
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5684973
                                                                break
                                                            rcx = rcx ^ 1548011021
                                                            _ma = rdx + (rcx << 2) & 18446744073709551615
                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                            else:
                                                                wrmem(_ma, 4, (rax & 0xffffffff))
                                                            steps += 1
                                                            rip = 5689406
                                                        else:
                                                            if rip == 5684991:
                                                                rax = -(r14 + r14 + 14468 & 3096022042) & 4294967295
                                                                rax = rax + r14 + 1548018255 & 4294967295 ^ 1548011021
                                                                rcx = rax * 13000 & 4294967295 ^ 2134823876
                                                                rax = (rax * 26000 & 4269647744) + rcx - 2134823876 & 4294967295
                                                                rcx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                rax = rax - rcx & 4294967295
                                                                rcx = -(r14 + r14 + 2 & 2453483332) & 4294967295
                                                                rcx = rcx + r14 + 1226741667 & 4294967295
                                                                rdx = 13936
                                                                rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                                rbx = rbx - 1403 & 4294967295
                                                                rdx = rcx & 65535
                                                                rax = rcx >> 16 ^ 19696
                                                                rdx = rdx ^ 6429
                                                                rcx = f_832
                                                                rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                rsi = 1548011021
                                                                rax = rax ^ 1548011021
                                                                rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rdx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                rcx = rcx ^ 1548011021
                                                                rdx = 0
                                                                _d = rcx
                                                                _n = rax
                                                                _q = _n // _d
                                                                _r = _n % _d
                                                                rax = _q & 4294967295
                                                                rdx = _r & 4294967295
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5688854
                                                                    break
                                                                rcx = rax + rax & 3096022042
                                                                steps += 1
                                                                if steps >= max_steps:
                                                                    rip = 5688863
                                                                    break
                                                                rcx = -rcx & 4294967295
                                                                rax = rax + rcx + 1548011021 & 4294967295
                                                                steps += 1
                                                                rip = 5689238
                                                            elif rip == 5684819:
                                                                rax = rax ^ 1548011021
                                                                _ma = rdx + (rax << 2) & 18446744073709551615
                                                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                    vreg[(_ma - 1075838976) >> 2] = (rcx & 0xffffffff)
                                                                else:
                                                                    wrmem(_ma, 4, (rcx & 0xffffffff))
                                                                steps += 1
                                                                rip = 5689406
                                                            elif rip == 5684973:
                                                                rcx = rcx ^ 1548011021
                                                                _ma = rdx + (rcx << 2) & 18446744073709551615
                                                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                    vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                else:
                                                                    wrmem(_ma, 4, (rax & 0xffffffff))
                                                                steps += 1
                                                                rip = 5689406
                                                            else:
                                                                raise KeyError(rip)
                                                else:
                                                    if rip == 5685463:
                                                        rdx = rdx - 1115 & 4294967295
                                                        rax = -(r14 + r14 + 2 & 2018007186) & 4294967295
                                                        rcx = r14 + rax + 1009003594 & 4294967295
                                                        rax = f_832
                                                        r8 = r8 & 4294967295 ^ 1240665234
                                                        r9 = r9 & 4294967295 ^ 3120184974
                                                        r10 = r10 & 1945402640
                                                        rsi = r10 + r9 + 1268824322 & 4294967295
                                                        rdi = ((rsi * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rsi = rsi - rdi & 4294967295
                                                        rdi = 13936
                                                        rcx = (rcx ^ (_ro0_u[rsi] if rsi < _ro0_n else rdmem((13936 + (rsi << 2)) & 0xffffffffffffffff, 4)))
                                                        rsi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rcx = rcx >> 16 ^ 14794
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        f_212 = f_212 & 18446744069414584320 | rax
                                                        rcx = f_3584
                                                        rsi = rsi ^ 1548011021
                                                        _ma = rcx + (rsi << 2) & 18446744073709551615
                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                            vreg[(_ma - 1075838976) >> 2] = rax
                                                        else:
                                                            wrmem(_ma, 4, rax)
                                                        r13 = rdx
                                                        steps += 1
                                                        rip = 5689406
                                                    else:
                                                        if rip == 5685746:
                                                            r13 = r13 - 1147 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                            rax = rax + r14 + 1548011022 & 4294967295
                                                            rcx = (rax | 3960536390) ^ 272892425
                                                            rdx = rax | 2136801263
                                                            rsi = rcx & 821506843 ^ rdx
                                                            rsi = rsi + rsi & 4294967295 ^ 3647466029
                                                            rcx = rcx + rsi + 1548011022 & 4294967295
                                                            f_212 = f_212 & 18446744069414584320 | rcx
                                                            rcx = rax ^ 1548011021
                                                            rdx = -(rcx + rcx + 14466 & 3096022042) & 4294967295
                                                            rcx = rcx + rdx + 1548018254 & 4294967295 ^ 1548011021
                                                            rdx = rcx * 13000 & 4294967295 ^ 4019779583
                                                            rcx = (rcx * 26000 & 3744591856) + rdx + 275187713 & 4294967295
                                                            rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rcx = rcx - rdx & 4294967295
                                                            rdx = 13936
                                                            rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                            rcx = f_832
                                                            r8 = r8 & 4294967295 ^ 1240665234
                                                            rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rax = rax >> 16 ^ 22954
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rcx = f_3536
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5685965
                                                                break
                                                            rdx = rdx ^ 1548011021
                                                            _ma = rcx + (rdx << 2) & 18446744073709551615
                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                            else:
                                                                wrmem(_ma, 4, (rax & 0xffffffff))
                                                            steps += 1
                                                            rip = 5689406
                                                        else:
                                                            if rip < 5685982:
                                                                if rip < 5685448:
                                                                    if rip == 5685324:
                                                                        rcx = rax + rax & 26
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5688863
                                                                            break
                                                                        rcx = -rcx & 4294967295
                                                                        rax = rax + rcx + 1548011021 & 4294967295
                                                                        steps += 1
                                                                        rip = 5689238
                                                                    elif rip == 5685336:
                                                                        r13 = r13 - 1315 & 4294967295
                                                                        rax = -(r14 + r14 + 2 & 2656402852) & 4294967295
                                                                        rax = rax + r14 + 1328201427 & 4294967295
                                                                        r9 = r9 & 4294967295 ^ 1935243133
                                                                        r10 = r10 & 3870486256
                                                                        rcx = r10 + r9 - 1841201133 & 4294967295
                                                                        rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                        rcx = rcx - rdx & 4294967295
                                                                        rdx = 13936
                                                                        rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                                        rax = rax >> 16 ^ 19140
                                                                        rcx = f_832
                                                                        rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                        rdi = rdi ^ 1548011021
                                                                        rsp = rsp - 8 & 18446744073709551615
                                                                        wrmem(rsp, 8, 5685448)
                                                                        rax = alloc(rdi)
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5685448
                                                                            break
                                                                        f_3592 = rax
                                                                        steps += 1
                                                                        rip = 5689406
                                                                    else:
                                                                        raise KeyError(rip)
                                                                else:
                                                                    if rip == 5685448:
                                                                        f_3592 = rax
                                                                        steps += 1
                                                                        rip = 5689406
                                                                    elif rip == 5685732:
                                                                        cf = 1 if f_3592 & 4294967295 < 1 else 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5689230
                                                                            break
                                                                        rax = 1548011021
                                                                        rax = 1548011021 - cf & 4294967295
                                                                        steps += 1
                                                                        rip = 5689238
                                                                    elif rip == 5685965:
                                                                        rdx = rdx ^ 1548011021
                                                                        _ma = rcx + (rdx << 2) & 18446744073709551615
                                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                            vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                                        else:
                                                                            wrmem(_ma, 4, (rax & 0xffffffff))
                                                                        steps += 1
                                                                        rip = 5689406
                                                                    else:
                                                                        raise KeyError(rip)
                                                            else:
                                                                if rip < 5686227:
                                                                    if rip == 5685982:
                                                                        rbx = rbx - 1389 & 4294967295
                                                                        rax = -(r14 + r14 + 2 & 2072813568) & 4294967295
                                                                        rax = rax + r14 + 1036406785 & 4294967295
                                                                        r9 = r9 & 4294967295 ^ 4160716349
                                                                        r10 = r10 & 4026465392
                                                                        rcx = r10 + r9 + 228292947 & 4294967295
                                                                        rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                        rcx = rcx - rdx & 4294967295
                                                                        rdx = 13936
                                                                        rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                                        rax = rax >> 16 ^ 14376
                                                                        rcx = f_832
                                                                        rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                        rdi = rdi ^ 1548011021
                                                                        rsp = rsp - 8 & 18446744073709551615
                                                                        wrmem(rsp, 8, 5686093)
                                                                        rax = alloc(rdi)
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5686093
                                                                            break
                                                                        f_3464 = rax
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5690026
                                                                            break
                                                                        r13 = rbx & 4294967295
                                                                        steps += 1
                                                                        rip = 5689406
                                                                    elif rip == 5686093:
                                                                        f_3464 = rax
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5690026
                                                                            break
                                                                        r13 = rbx & 4294967295
                                                                        steps += 1
                                                                        rip = 5689406
                                                                    elif rip == 5686108:
                                                                        rbx = rbx - 1191 & 4294967295
                                                                        rcx = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                        rcx = rcx + r14 + 1548011022 & 4294967295
                                                                        r9 = r9 & 4294967295 ^ 3183325181
                                                                        r10 = r10 & 2071683056
                                                                        rax = r10 + r9 + 1205684115 & 4294967295
                                                                        rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                        rax = rax - rdx & 4294967295
                                                                        rdx = 13936
                                                                        rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                                        rcx = rcx >> 16 ^ 22954
                                                                        rax = f_832
                                                                        rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                        f_212 = f_212 & 18446744069414584320 | rdi
                                                                        rdi = rdi ^ 1548011021
                                                                        rsp = rsp - 8 & 18446744073709551615
                                                                        wrmem(rsp, 8, 5686227)
                                                                        rax = alloc(rdi)
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5686227
                                                                            break
                                                                        f_3360 = rax
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5690026
                                                                            break
                                                                        r13 = rbx & 4294967295
                                                                        steps += 1
                                                                        rip = 5689406
                                                                    else:
                                                                        raise KeyError(rip)
                                                                else:
                                                                    if rip == 5686227:
                                                                        f_3360 = rax
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5690026
                                                                            break
                                                                        r13 = rbx & 4294967295
                                                                        steps += 1
                                                                        rip = 5689406
                                                                    elif rip == 5686242:
                                                                        rax = 0
                                                                        rcx = 0
                                                                        _a = rdx & 4294967295
                                                                        cf = 1 if _a < 2608248130 else 0
                                                                        rax = 1 if _a != 2608248130 else 0
                                                                        rcx = 1 if _a == 2608248130 else 0
                                                                        rsi = rcx + rcx & 4294967295
                                                                        r15 = rax * 4294966015 - rsi + rbx & 4294967295
                                                                        rcx = rcx + rbx & 4294967295
                                                                        rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                                        r13 = 1345152
                                                                        _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v1 & 18446744073709551615
                                                                        rcx = 5686242
                                                                        rax = rax + 5686242 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5686306:
                                                                        rsi = r14 + r14 + 2 & 4294967295
                                                                        rax = -(rsi & 757513200) & 4294967295
                                                                        r11 = r14 + rax + 378756601 & 4294967295
                                                                        rax = -(r14 + r14 + 406734022 & 3096022042) & 4294967295
                                                                        rax = rax + r14 - 396105616 & 4294967295
                                                                        rdx = f_832
                                                                        rax = rax ^ r11
                                                                        rcx = 0
                                                                        rdi = 0
                                                                        _a = rax
                                                                        cf = 1 if _a < 1255644149 else 0
                                                                        rcx = 1 if _a != 1255644149 else 0
                                                                        rdi = 1 if _a == 1255644149 else 0
                                                                        rax = rdi + (rdi << 3) & 4294967295
                                                                        rbx = (rcx << 3) - rcx + (rax << 1) + r15 & 4294967295
                                                                        r15 = r15 + rdi & 4294967295
                                                                        rax = (r15 - 4294967296 if r15 & 2147483648 else r15) & 18446744073709551615
                                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v1 & 18446744073709551615
                                                                        rcx = 5686306
                                                                        rax = rax + 5686306 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        raise KeyError(rip)
                                        else:
                                            if rip < 5687721:
                                                if rip == 5687545:
                                                    rbx = rbx - 1108 & 4294967295
                                                    r9 = r9 & 4294967295 ^ 794357055
                                                    r10 = r10 & 1588714096
                                                    rax = r10 + r9 - 700315055 & 4294967295
                                                    rcx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                    rax = rax - rcx & 4294967295
                                                    rcx = -(r14 + r14 + 2 & 865253156) & 4294967295
                                                    rcx = rcx + r14 + 432626579 & 4294967295
                                                    rdx = 13936
                                                    rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                    rax = rcx & 65535 ^ 54573
                                                    rdx = f_832
                                                    rcx = rcx >> 16
                                                    rsi = rcx ^ 1548016170
                                                    rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    rdi = 1548011021
                                                    rax = rax ^ 1548011021
                                                    f_212 = f_212 & 18446744069414584320 | rsi
                                                    rcx = rcx ^ 7207
                                                    rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                    f_212 = f_212 & 18446744069414584320 | rcx
                                                    rcx = rcx ^ 1548011021
                                                    rsi = 1 if rax > rcx else 0
                                                    rsi = rsi | 1548011020
                                                    r8 = r8 & 4294967295 ^ 1240665234
                                                    _ma = rdx + (r8 << 2) & 18446744073709551615
                                                    if 1075838976 <= _ma < vend and not (_ma & 3):
                                                        vreg[(_ma - 1075838976) >> 2] = rsi
                                                    else:
                                                        wrmem(_ma, 4, rsi)
                                                    steps += 1
                                                    if steps >= max_steps:
                                                        rip = 5690026
                                                        break
                                                    r13 = rbx & 4294967295
                                                    steps += 1
                                                    rip = 5689406
                                                else:
                                                    if rip == 5686691:
                                                        rbx = rbx - 1245 & 4294967295
                                                        rax = -(r14 + r14 + 2 & 2062805606) & 4294967295
                                                        rax = rax + r14 + 1031402804 & 4294967295
                                                        rcx = ~rax & 32
                                                        rdx = rcx
                                                        rdx = -(rdx + rdx) & 4294967295
                                                        rcx = rcx + rdx + 118428458 & 4294967295 ^ 52368171
                                                        rdx = rcx + rcx & 1376865922
                                                        rcx = rcx - rdx & 4294967295
                                                        rdx = 1 if rcx == 68157439 else 0
                                                        rdx = rdx << 6 & 4294967295
                                                        rcx = rdx + r14 - 31 & 4294967295
                                                        rdx = rdx + r14 & 4294967295
                                                        rdx = rdx + rdx - 62 & 3058909626
                                                        rcx = rcx - rdx + 1529454813 & 4294967295 ^ 1529454845
                                                        rdx = rcx * 13000 & 4294967295 ^ 4261085039
                                                        rcx = (rcx * 26000 & 4227202768) + rdx + 127911257 & 4294967295
                                                        rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rcx = rcx - rdx & 4294967295
                                                        rdx = 13936
                                                        rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                        rax = rax >> 16 ^ 14487
                                                        rcx = f_832
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rcx = f_3720
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5688323
                                                            break
                                                        rax = rax ^ 1548011021
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        steps += 1
                                                        rip = 5689238
                                                    else:
                                                        if rip == 5687131:
                                                            rbx = rbx - 1399 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 263600132) & 4294967295
                                                            rcx = r14 + rax + 131800067 & 4294967295
                                                            r9 = r9 & 4294967295 ^ 3740205051
                                                            r10 = (r10 & 3185442800) + r9 & 4294967295
                                                            rax = r10 + r10 + 1297608490 & 3096022032
                                                            r10 = r10 - rax - 2098152030 & 4294967295
                                                            f_212 = f_212 & 18446744069414584320 | r10
                                                            r10 = r10 ^ 1548011021
                                                            rax = ((r10 * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            r10 = r10 - rax & 4294967295
                                                            rax = 13936
                                                            rcx = (rcx ^ (_ro0_u[r10] if r10 < _ro0_n else rdmem((13936 + (r10 << 2)) & 0xffffffffffffffff, 4)))
                                                            rax = f_832
                                                            r8 = r8 & 4294967295 ^ 1240665234
                                                            rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rcx = rcx >> 16 ^ 565
                                                            rax = ((vreg[(_ma - 1075838976) >> 2] >> ((_ma & 3) << 3)) & 0xff if 1075838976 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < vend else rdmem(_ma, 1))
                                                            rax = rax & -256 | rax & 255 ^ 61
                                                            rcx = f_3408
                                                            rdx = rdx ^ 1548011021
                                                            wrmem(((rcx + rdx) & 0xffffffffffffffff), 1, (rax & 0xff))
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5690026
                                                                break
                                                            r13 = rbx & 4294967295
                                                            steps += 1
                                                            rip = 5689406
                                                        elif rip == 5686898:
                                                            rax = 0
                                                            rcx = 0
                                                            _a = rdx & 4294967295
                                                            cf = 1 if _a < 2608248098 else 0
                                                            rax = 1 if _a != 2608248098 else 0
                                                            rcx = 1 if _a == 2608248098 else 0
                                                            rax = rax + rcx & 4294967295
                                                            r15 = rax * 4294965952 + rsi & 4294967295
                                                            rsi = rsi + rcx & 4294967295
                                                            rax = (rsi - 4294967296 if rsi & 2147483648 else rsi) & 18446744073709551615
                                                            r13 = 1345152
                                                            _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                            rax = _v1 & 18446744073709551615
                                                            rcx = 5686898
                                                            rax = rax + 5686898 & 18446744073709551615
                                                            steps += 1
                                                            rip = rax
                                                        elif rip == 5686958:
                                                            cf = 1 if f_3352 & 4294967295 < 1 else 0
                                                            rax = 1548011021
                                                            rax = 1548011021 - cf & 4294967295
                                                            rbx = r15
                                                            steps += 1
                                                            rip = 5689238
                                                        else:
                                                            raise KeyError(rip)
                                            else:
                                                if rip < 5688015:
                                                    if rip == 5687901:
                                                        r9 = r9 & 4294967295 ^ 4257079087
                                                        r10 = r10 & 4219190864
                                                        rax = -(r14 + r14 + 2 & 2877770786) & 4294967295
                                                        rax = rax + r14 + 1438885394 & 4294967295
                                                        rcx = r10 + r9 + 131930209 & 4294967295
                                                        rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rcx = rcx - rdx & 4294967295
                                                        rdx = 13936
                                                        rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                        rbx = rbx - 1224 & 4294967295
                                                        rax = rax >> 16 ^ 20525
                                                        rcx = f_832
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rcx = f_3360
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5688323
                                                            break
                                                        rax = rax ^ 1548011021
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        steps += 1
                                                        rip = 5689238
                                                    elif rip == 5687721:
                                                        r13 = r13 - 1415 & 4294967295
                                                        rax = -(r14 + r14 + 2 & 779364294) & 4294967295
                                                        rcx = r14 + rax + 389682148 & 4294967295
                                                        r9 = r9 & 4294967295 ^ 4225429503
                                                        r10 = r10 & 4155891696
                                                        rax = r10 + r9 + 163579793 & 4294967295
                                                        rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rax = rax - rdx & 4294967295
                                                        rdx = -(rax + rax & 101402) & 4294967295
                                                        rax = rax + rdx + 1548011021 & 4294967295
                                                        f_212 = f_212 & 18446744069414584320 | rax
                                                        rdx = f_832
                                                        r8 = r8 & 4294967295 ^ 1240665234
                                                        rsi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rax = rax ^ 1548011021
                                                        rdi = 13936
                                                        rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                        rax = rcx ^ 389682147
                                                        f_212 = f_212 & 18446744069414584320 | rax
                                                        rcx = rcx >> 16 ^ 4820
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rcx = f_3512
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5687883
                                                            break
                                                        rsi = rsi ^ 1548011021
                                                        _ma = rcx + (rsi << 2) & 18446744073709551615
                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                            vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                        else:
                                                            wrmem(_ma, 4, (rax & 0xffffffff))
                                                        steps += 1
                                                        rip = 5689406
                                                    elif rip == 5687883:
                                                        rsi = rsi ^ 1548011021
                                                        _ma = rcx + (rsi << 2) & 18446744073709551615
                                                        if 1075838976 <= _ma < vend and not (_ma & 3):
                                                            vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                                        else:
                                                            wrmem(_ma, 4, (rax & 0xffffffff))
                                                        steps += 1
                                                        rip = 5689406
                                                    else:
                                                        raise KeyError(rip)
                                                else:
                                                    if rip == 5688174:
                                                        rbx = rbx - 1140 & 4294967295
                                                        rax = -(r14 + r14 + 14468 & 3096022042) & 4294967295
                                                        rcx = r14 + rax + 1548018255 & 4294967295
                                                        rax = f_832
                                                        rdx = -(r14 + r14 + 2 & 3692319132) & 4294967295
                                                        rdx = rdx + r14 + 1846159567 & 4294967295
                                                        rcx = rcx ^ 1548011021
                                                        rsi = rcx * 13000 & 4294967295 ^ 2694570732
                                                        rcx = (rcx * 26000 & 1094174160) + rsi + 1600396564 & 4294967295
                                                        rsi = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                        rcx = rcx - rsi & 4294967295
                                                        rsi = 13936
                                                        rdx = (rdx ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                        rdx = rdx >> 16 ^ 27620
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rdx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        rcx = f_3464
                                                        steps += 1
                                                        if steps >= max_steps:
                                                            rip = 5688323
                                                            break
                                                        rax = rax ^ 1548011021
                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                        steps += 1
                                                        rip = 5689238
                                                    else:
                                                        if rip == 5688015:
                                                            rbx = rbx - 1332 & 4294967295
                                                            rax = -(r14 + r14 + 2 & 3797989042) & 4294967295
                                                            rcx = r14 + rax + 1898994522 & 4294967295
                                                            r9 = r9 & 4294967295 ^ 4260754238
                                                            r10 = r10 & 4226541168
                                                            rax = r10 + r9 + 128255058 & 4294967295
                                                            rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                            rax = rax - rdx & 4294967295
                                                            rdx = -(rax + rax & 101402) & 4294967295
                                                            rax = rax + rdx + 1548011021 & 4294967295 ^ 1548011021
                                                            rdx = 13936
                                                            rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                            rcx = rcx >> 16 ^ 29918
                                                            rax = f_832
                                                            rcx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            r8 = r8 & 4294967295 ^ 1240665234
                                                            rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (r8 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                            rdx = f_3720
                                                            rax = rax ^ 1548011021
                                                            _ma = rdx + (rax << 2) & 18446744073709551615
                                                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                                                vreg[(_ma - 1075838976) >> 2] = rcx
                                                            else:
                                                                wrmem(_ma, 4, rcx)
                                                            steps += 1
                                                            if steps >= max_steps:
                                                                rip = 5690026
                                                                break
                                                            r13 = rbx & 4294967295
                                                            steps += 1
                                                            rip = 5689406
                                                        else:
                                                            if rip < 5688879:
                                                                if rip < 5688518:
                                                                    if rip == 5688323:
                                                                        rax = rax ^ 1548011021
                                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                        steps += 1
                                                                        rip = 5689238
                                                                    elif rip == 5688338:
                                                                        cf = 1 if f_3680 & 4294967295 < 1 else 0
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5689230
                                                                            break
                                                                        rax = 1548011021
                                                                        rax = 1548011021 - cf & 4294967295
                                                                        steps += 1
                                                                        rip = 5689238
                                                                    elif rip == 5688500:
                                                                        rax = rax ^ 1548011021
                                                                        rax = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                        rbx = r13
                                                                        steps += 1
                                                                        rip = 5689238
                                                                    else:
                                                                        raise KeyError(rip)
                                                                else:
                                                                    if rip == 5688518:
                                                                        rbx = rbx - 1278 & 4294967295
                                                                        rax = -(r14 + r14 + 2 & 4076300656) & 4294967295
                                                                        rax = rax + r14 + 2038150329 & 4294967295
                                                                        rcx = rax + rax & 4294967295 ^ 4076300656
                                                                        rdx = rcx + rcx & 14232
                                                                        rsi = rcx - rdx & 4294967295
                                                                        rdx = -rdx & 4294967295
                                                                        rcx = rcx + rdx + 15309 & 14466
                                                                        rdx = rsi + rsi + 30618 & 8196
                                                                        rcx = rcx - rdx + 2012567347 & 4294967295 ^ 867467699
                                                                        rdx = -(rcx + rcx & 142797116) & 4294967295
                                                                        rcx = rcx + rdx + 341800191 & 4294967295 ^ 1344183039
                                                                        rdx = (rax ^ 2038147321) + rcx & 4294967295
                                                                        rcx = rdx ^ 4294950911
                                                                        rdx = rdx & 4294950911
                                                                        rcx = (rcx + (rdx << 1)) * 13000 + 213005000 & 4294967295
                                                                        rdx = ((rcx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                        rcx = rcx - rdx & 4294967295
                                                                        rdx = 13936
                                                                        rax = (rax ^ (_ro0_u[rcx] if rcx < _ro0_n else rdmem((13936 + (rcx << 2)) & 0xffffffffffffffff, 4)))
                                                                        rax = rax >> 16
                                                                        rcx = rax ^ 1548008088
                                                                        f_212 = f_212 & 18446744069414584320 | rcx
                                                                        rcx = f_832
                                                                        rax = rax ^ 31893
                                                                        r10 = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                        r10 = r10 ^ 1548011021
                                                                        r11 = f_80 & 4294967295
                                                                        r9 = r11 + (r10 << 2) & 18446744073709551615
                                                                        rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := 7412368) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                        rsi = rdmem(7409768, 8)
                                                                        rdx = rdx & 578459292
                                                                        rdx = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rsi + rdx) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                        rsi = r9 + rdx + 578459294 & 4294967295
                                                                        rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := 7409832) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                        rax = 2453762273
                                                                        rdi = rdi ^ 2453762273
                                                                        rsi = rsi & rdi
                                                                        rcx = rdmem(7412376, 8)
                                                                        rax = 8101686539900007000
                                                                        rcx = rcx ^ 8101686539900007000
                                                                        rdx = rdx + r9 + 578459296 & 4294967295
                                                                        rax = r9 * 1991943767 & 4294967295
                                                                        rax = (rax ^ (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r11 + (r10 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        rax = (rax ^ (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + rsi) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        rdx = rdx & rdi
                                                                        rax = (rax ^ (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + rdx) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4))))
                                                                        rax = rax ^ 1421881545
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5688854
                                                                            break
                                                                        rcx = rax + rax & 3096022042
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5688863
                                                                            break
                                                                        rcx = -rcx & 4294967295
                                                                        rax = rax + rcx + 1548011021 & 4294967295
                                                                        steps += 1
                                                                        rip = 5689238
                                                                    elif rip == 5688854:
                                                                        rcx = rax + rax & 3096022042
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5688863
                                                                            break
                                                                        rcx = -rcx & 4294967295
                                                                        rax = rax + rcx + 1548011021 & 4294967295
                                                                        steps += 1
                                                                        rip = 5689238
                                                                    elif rip == 5688863:
                                                                        rcx = -rcx & 4294967295
                                                                        rax = rax + rcx + 1548011021 & 4294967295
                                                                        steps += 1
                                                                        rip = 5689238
                                                                    else:
                                                                        raise KeyError(rip)
                                                            else:
                                                                if rip < 5689101:
                                                                    if rip == 5688879:
                                                                        rax = 0
                                                                        rcx = 0
                                                                        _a = rdx & 4294967295
                                                                        cf = 1 if _a < 2608248191 else 0
                                                                        rax = 1 if _a != 2608248191 else 0
                                                                        rcx = 1 if _a == 2608248191 else 0
                                                                        rsi = rcx + (rcx << 3) & 4294967295
                                                                        rax = rax * 4294966239 & 4294967295
                                                                        r15 = rax + (rsi << 2) + rbx & 4294967295
                                                                        rbx = rbx + rcx & 4294967295
                                                                        rax = (rbx - 4294967296 if rbx & 2147483648 else rbx) & 18446744073709551615
                                                                        r13 = 1345152
                                                                        _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v1 & 18446744073709551615
                                                                        rcx = 5688879
                                                                        rax = rax + 5688879 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    elif rip == 5688941:
                                                                        r15 = r15 - 1093 & 4294967295
                                                                        rax = -(r14 + r14 + 2 & 3096022042) & 4294967295
                                                                        rcx = r14 + rax + 1548011022 & 4294967295
                                                                        r9 = r9 & 4294967295 ^ 3724540409
                                                                        r10 = r10 & 3154113520
                                                                        rax = r10 + r9 + 664468887 & 4294967295
                                                                        rdx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                                        rax = rax - rdx & 4294967295
                                                                        rdx = -(rax + rax & 101402) & 4294967295
                                                                        rax = rax + rdx + 1548011021 & 4294967295
                                                                        f_212 = f_212 & 18446744069414584320 | rax
                                                                        rax = rax ^ 1548011021
                                                                        rdx = 13936
                                                                        rcx = (rcx ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                                        rcx = rcx >> 16 ^ 22954
                                                                        rax = f_832
                                                                        rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rax + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                                        rdi = rdi ^ 1548011021
                                                                        rsp = rsp - 8 & 18446744073709551615
                                                                        wrmem(rsp, 8, 5689084)
                                                                        rax = alloc(rdi)
                                                                        steps += 1
                                                                        if steps >= max_steps:
                                                                            rip = 5689084
                                                                            break
                                                                        f_3512 = rax
                                                                        r13 = r15
                                                                        steps += 1
                                                                        rip = 5689406
                                                                    elif rip == 5689084:
                                                                        f_3512 = rax
                                                                        r13 = r15
                                                                        steps += 1
                                                                        rip = 5689406
                                                                    else:
                                                                        raise KeyError(rip)
                                                                else:
                                                                    if rip == 5689101:
                                                                        rax = 1 if rdx & 4294967295 ^ 2147483648 > 460764450 else 0
                                                                        _a = rdx & 4294967295
                                                                        cf = 1 if _a < 2608248099 else 0
                                                                        rsi = 1 if _a ^ 2147483648 < 460764451 else 0
                                                                        rdi = rsi * 1083 & 4294967295
                                                                        rcx = rax * 1066 + rdi + r15 & 4294967295
                                                                        rax = rsi + r15 + 1060 & 4294967295
                                                                        rax = rax - 4294967296 if rax & 2147483648 else rax
                                                                        _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                        rax = _v1 & 18446744073709551615
                                                                        rsi = 5689101
                                                                        rax = rax + 5689101 & 18446744073709551615
                                                                        steps += 1
                                                                        rip = rax
                                                                    else:
                                                                        if rip == 5689171:
                                                                            rax = 0
                                                                            rsi = 0
                                                                            _a = rdx & 4294967295
                                                                            cf = 1 if _a < 2608248097 else 0
                                                                            rax = 1 if _a != 2608248097 else 0
                                                                            rsi = 1 if _a == 2608248097 else 0
                                                                            rax = rax + rsi & 4294967295
                                                                            rbx = rax * 4294966213 + rcx & 4294967295
                                                                            rcx = rcx + rsi & 4294967295
                                                                            rax = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                                                            rax = _v1 & 18446744073709551615
                                                                            rcx = 5689171
                                                                            rax = rax + 5689171 & 18446744073709551615
                                                                            steps += 1
                                                                            rip = rax
                                                                        elif rip == 5689222:
                                                                            cf = 1 if f_3648 & 4294967295 < 1 else 0
                                                                            steps += 1
                                                                            if steps >= max_steps:
                                                                                rip = 5689230
                                                                                break
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5689238
                                                                        elif rip == 5689230:
                                                                            rax = 1548011021
                                                                            rax = 1548011021 - cf & 4294967295
                                                                            steps += 1
                                                                            rip = 5689238
                                                                        else:
                                                                            raise KeyError(rip)
                    else:
                        if rip == 5689326:
                            r13 = r13 - 2 & 4294967295
                            rax = rax & 255 ^ 182
                            rcx = rax & 104
                            rcx = -(rcx + rcx) & 4294967295
                            rax = rax + rcx + 851242856 & 4294967295 ^ 200671091
                            rcx = -(rax + rax & 1644174390) & 4294967295
                            rax = rax + rcx + 1937788443 & 4294967295 ^ 378378422
                            steps += 1
                            if steps >= max_steps:
                                rip = 5689386
                                break
                            r13 = r13 - 1090 & 4294967295
                            rcx = f_832
                            rdx = r8 & 4294967295
                            _ma = rcx + (rdx << 2) & 18446744073709551615
                            if 1075838976 <= _ma < vend and not (_ma & 3):
                                vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                            else:
                                wrmem(_ma, 4, (rax & 0xffffffff))
                            steps += 1
                            if steps >= max_steps:
                                rip = 5689406
                                break
                            rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                            r11 = r14 + rax + 1548011023 & 4294967295
                            rax = 0
                            rcx = 0
                            _a = r11
                            cf = 1 if _a < 1548005375 else 0
                            rax = 1 if _a != 1548005375 else 0
                            rcx = 1 if _a == 1548005375 else 0
                            rdx = rcx * 1075 & 4294967295
                            r15 = rax * 1044 + r13 + rdx & 4294967295
                            rax = rcx + r13 + 1070 & 4294967295
                            rax = rax - 4294967296 if rax & 2147483648 else rax
                            r13 = 1345152
                            _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                            rax = _v1 & 18446744073709551615
                            rcx = 5689406
                            rax = rax + 5689406 & 18446744073709551615
                            steps += 1
                            rip = rax
                        else:
                            if rip == 5689386:
                                r13 = r13 - 1090 & 4294967295
                                rcx = f_832
                                rdx = r8 & 4294967295
                                _ma = rcx + (rdx << 2) & 18446744073709551615
                                if 1075838976 <= _ma < vend and not (_ma & 3):
                                    vreg[(_ma - 1075838976) >> 2] = (rax & 0xffffffff)
                                else:
                                    wrmem(_ma, 4, (rax & 0xffffffff))
                                steps += 1
                                if steps >= max_steps:
                                    rip = 5689406
                                    break
                                rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                r11 = r14 + rax + 1548011023 & 4294967295
                                rax = 0
                                rcx = 0
                                _a = r11
                                cf = 1 if _a < 1548005375 else 0
                                rax = 1 if _a != 1548005375 else 0
                                rcx = 1 if _a == 1548005375 else 0
                                rdx = rcx * 1075 & 4294967295
                                r15 = rax * 1044 + r13 + rdx & 4294967295
                                rax = rcx + r13 + 1070 & 4294967295
                                rax = rax - 4294967296 if rax & 2147483648 else rax
                                r13 = 1345152
                                _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                rax = _v1 & 18446744073709551615
                                rcx = 5689406
                                rax = rax + 5689406 & 18446744073709551615
                                steps += 1
                                rip = rax
                            else:
                                if rip == 5689406:
                                    rax = -(r14 + r14 + 4 & 3096022042) & 4294967295
                                    r11 = r14 + rax + 1548011023 & 4294967295
                                    rax = 0
                                    rcx = 0
                                    _a = r11
                                    cf = 1 if _a < 1548005375 else 0
                                    rax = 1 if _a != 1548005375 else 0
                                    rcx = 1 if _a == 1548005375 else 0
                                    rdx = rcx * 1075 & 4294967295
                                    r15 = rax * 1044 + r13 + rdx & 4294967295
                                    rax = rcx + r13 + 1070 & 4294967295
                                    rax = rax - 4294967296 if rax & 2147483648 else rax
                                    r13 = 1345152
                                    _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                    rax = _v1 & 18446744073709551615
                                    rcx = 5689406
                                    rax = rax + 5689406 & 18446744073709551615
                                    steps += 1
                                    rip = rax
                                else:
                                    if rip < 5690019:
                                        if rip == 5689511:
                                            rsi = 1 if rdx & 4294967295 ^ 2147483648 > 460764459 else 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248108 else 0
                                            rdi = 1 if _a ^ 2147483648 < 460764460 else 0
                                            rax = (rdi << 4) - rdi - rdi & 4294967295
                                            rsi = rsi << 2 & 4294967295
                                            rax = rax - rsi + rcx & 4294967295
                                            rcx = rcx + rdi & 4294967295
                                            rcx = (rcx - 4294967296 if rcx & 2147483648 else rcx) & 18446744073709551615
                                            _v1 = (_roc_i[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((r13 + (rcx << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else ((_tmp := rdmem(_ma, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rcx = _v1 & 18446744073709551615
                                            rsi = 5689511
                                            rcx = rcx + 5689511 & 18446744073709551615
                                            steps += 1
                                            rip = rcx
                                        elif rip == 5689717:
                                            rcx = 0
                                            rsi = 0
                                            _a = rdx & 4294967295
                                            cf = 1 if _a < 2608248108 else 0
                                            rcx = 1 if _a != 2608248108 else 0
                                            rsi = 1 if _a == 2608248108 else 0
                                            rdx = rsi + (rsi << 2) & 4294967295
                                            rcx = rcx * 4294966234 & 4294967295
                                            rbx = rcx + (rdx << 1) + rax & 4294967295
                                            rax = rax + rsi & 4294967295
                                            rax = rax - 4294967296 if rax & 2147483648 else rax
                                            rcx = 1345152
                                            _v1 = (_ro1_i[rax] if rax < _ro1_n else ((_tmp := rdmem((1345152 + (rax << 2)) & 0xffffffffffffffff, 4)) - 0x100000000 if _tmp & 0x80000000 else _tmp))
                                            rax = _v1 & 18446744073709551615
                                            rcx = 5689717
                                            rax = rax + 5689717 & 18446744073709551615
                                            steps += 1
                                            rip = rax
                                        elif rip == 5689873:
                                            rax = -(r14 + r14 + 2 & 2521551256) & 4294967295
                                            rax = rax + r14 + 1260775629 & 4294967295
                                            rcx = -(r14 + r14 + 14468 & 3096022042) & 4294967295
                                            rcx = rcx + r14 + 1548018255 & 4294967295 ^ 1548011021
                                            rdx = rcx * 13000 & 4294967295
                                            rcx = rcx * 26000 & 3096022032
                                            rdx = rdx - rcx + 1548011021 & 4294967295 ^ 1548011021
                                            rcx = ((rdx * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                            rdx = rdx - rcx & 4294967295
                                            rcx = 13936
                                            rax = (rax ^ (_ro0_u[rdx] if rdx < _ro0_n else rdmem((13936 + (rdx << 2)) & 0xffffffffffffffff, 4)))
                                            rax = rax >> 16
                                            rcx = f_832
                                            rax = rax ^ 20171
                                            rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rcx + (rax << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                            rdi = rdi ^ 1548011021
                                            rsp = rsp - 8 & 18446744073709551615
                                            wrmem(rsp, 8, 5690019)
                                            rax = alloc(rdi)
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5690019
                                                break
                                            f_3680 = rax
                                            steps += 1
                                            if steps >= max_steps:
                                                rip = 5690026
                                                break
                                            r13 = rbx & 4294967295
                                            steps += 1
                                            rip = 5689406
                                        else:
                                            raise KeyError(rip)
                                    else:
                                        if rip < 5690037:
                                            if rip == 5690019:
                                                f_3680 = rax
                                                steps += 1
                                                if steps >= max_steps:
                                                    rip = 5690026
                                                    break
                                                r13 = rbx & 4294967295
                                                steps += 1
                                                rip = 5689406
                                            elif rip == 5690026:
                                                r13 = rbx & 4294967295
                                                steps += 1
                                                rip = 5689406
                                            else:
                                                raise KeyError(rip)
                                        else:
                                            if rip == 5690037:
                                                rax = 7234 + r14 & 4294967295
                                                rcx = rax ^ 2663374847
                                                rax = rcx + ((rax & 515891199) << 1) & 4294967295
                                                rax = rax * 13000 - 2141637944 & 4294967295
                                                rcx = ((rax * r12 & 18446744073709551615) >> 47) * 39123 & 4294967295
                                                rax = rax - rcx & 4294967295
                                                rbx = rbx - 1286 & 4294967295
                                                rcx = -(rax + rax & 101402) & 4294967295
                                                rax = rax + rcx + 1548011021 & 4294967295 ^ 1548011021
                                                rcx = 13936
                                                r11 = ((r11 & 0xffffffff) ^ (_ro0_u[rax] if rax < _ro0_n else rdmem((13936 + (rax << 2)) & 0xffffffffffffffff, 4)))
                                                r11 = r11 >> 16 ^ 4989
                                                rdi = (_roc_u[(_ma - 0xC0000) >> 2] if 0xC0000 <= (_ma := ((rdx + (r11 << 2)) & 0xffffffffffffffff)) < 0x150000 and not (_ma & 3) else (vreg[(_ma - 1075838976) >> 2] if 1075838976 <= _ma < vend and not (_ma & 3) else rdmem(_ma, 4)))
                                                rdi = rdi ^ 1548011021
                                                rsp = rsp - 8 & 18446744073709551615
                                                wrmem(rsp, 8, 5690157)
                                                rax = alloc(rdi)
                                                steps += 1
                                                if steps >= max_steps:
                                                    rip = 5690157
                                                    break
                                                f_3584 = rax
                                                steps += 1
                                                if steps >= max_steps:
                                                    rip = 5690026
                                                    break
                                                r13 = rbx & 4294967295
                                                steps += 1
                                                rip = 5689406
                                            elif rip == 5690157:
                                                f_3584 = rax
                                                steps += 1
                                                if steps >= max_steps:
                                                    rip = 5690026
                                                    break
                                                r13 = rbx & 4294967295
                                                steps += 1
                                                rip = 5689406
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
    frame[832] = f_832
    frame[1352] = f_1352
    frame[3352] = f_3352
    frame[3360] = f_3360
    frame[3376] = f_3376
    frame[3400] = f_3400
    frame[3408] = f_3408
    frame[3456] = f_3456
    frame[3464] = f_3464
    frame[3496] = f_3496
    frame[3512] = f_3512
    frame[3528] = f_3528
    frame[3536] = f_3536
    frame[3584] = f_3584
    frame[3592] = f_3592
    frame[3600] = f_3600
    frame[3640] = f_3640
    frame[3648] = f_3648
    frame[3680] = f_3680
    frame[3720] = f_3720
    frame[3752] = f_3752
    return rip, steps

def _make_block(bid):
    def _fn(m):
        rip, _ = run_vm(m, entry=bid, max_steps=1, use_hooks=False)
        return rip
    return _fn

for _bid in (5666435, 5666460, 5666663, 5666718, 5666776, 5666838, 5666896, 5666958, 5667011, 5667271, 5667382, 5667435, 5667491, 5667550, 5667610, 5667670, 5667861, 5667917, 5667975, 5668037, 5668232, 5668288, 5668352, 5668409, 5668617, 5668678, 5668738, 5668796, 5668960, 5669023, 5669083, 5669152, 5669290, 5669349, 5669409, 5669473, 5669531, 5669680, 5669697, 5669757, 5669823, 5669976, 5670030, 5670097, 5670112, 5670170, 5670222, 5670394, 5670450, 5670509, 5670621, 5670636, 5670695, 5670751, 5671016, 5671081, 5671142, 5671321, 5671334, 5671394, 5671542, 5671607, 5671759, 5671813, 5671872, 5671888, 5672042, 5672099, 5672237, 5672294, 5672454, 5672514, 5672578, 5672713, 5672728, 5672786, 5672848, 5672864, 5672924, 5672991, 5673201, 5673269, 5673329, 5673389, 5673542, 5673560, 5673764, 5673821, 5673877, 5673892, 5673952, 5674011, 5674025, 5674086, 5674145, 5674269, 5674331, 5674489, 5674551, 5674607, 5674745, 5674758, 5674822, 5674881, 5675046, 5675103, 5675157, 5675173, 5675231, 5675287, 5675323, 5675475, 5675539, 5675554, 5675624, 5675768, 5675830, 5675979, 5676041, 5676197, 5676348, 5676416, 5676543, 5676599, 5676856, 5677013, 5677080, 5677235, 5677305, 5677424, 5677494, 5677727, 5677792, 5677930, 5678139, 5678199, 5678380, 5678450, 5678587, 5678599, 5678660, 5678923, 5678982, 5679138, 5679195, 5679261, 5679421, 5679474, 5679695, 5679754, 5679770, 5679827, 5679973, 5679999, 5680058, 5680197, 5680252, 5680408, 5680467, 5680581, 5680596, 5680654, 5681039, 5681091, 5681441, 5681644, 5681699, 5682029, 5682042, 5682103, 5682231, 5682289, 5682305, 5682361, 5682376, 5682544, 5682655, 5682814, 5682992, 5683005, 5683146, 5683159, 5683389, 5683612, 5683839, 5684079, 5684219, 5684234, 5684370, 5684386, 5684693, 5684819, 5684835, 5684973, 5684991, 5685161, 5685324, 5685336, 5685448, 5685463, 5685610, 5685732, 5685746, 5685965, 5685982, 5686093, 5686108, 5686227, 5686242, 5686306, 5686427, 5686691, 5686898, 5686958, 5686985, 5687131, 5687545, 5687721, 5687883, 5687901, 5688015, 5688174, 5688323, 5688338, 5688500, 5688518, 5688854, 5688863, 5688879, 5688941, 5689084, 5689101, 5689171, 5689222, 5689230, 5689238, 5689326, 5689386, 5689406, 5689503, 5689511, 5689717, 5689873, 5690019, 5690026, 5690037, 5690157):
    BLOCKS[_bid] = _make_block(_bid)

