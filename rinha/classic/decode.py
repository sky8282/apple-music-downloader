#!/usr/bin/env python3
"""Pure-stdlib decoder for lib_kr6 88-word RK88 -> AES-128 key.

Statically calibrated from libCoreFP.so (SHA256 cc75fb416f3f03b283d16a22d2ffb130a03c830a6a66f291389472bae524b175):
  - M_INV[24] (byte 3, >>24): rodata @ 0x10ac50 (loop 0x493e21..0x493e89)
  - M_INV[16] (byte 2, >>16): rodata @ 0x047e90 (loop 0x493e0f..0x493e7f)
  - M_INV[ 8] (byte 1, >> 8): rodata @ 0x0b99e0 (loop 0x493e56..0x493e6b)
  - M_INV[ 0] (byte 0, &0xff): rodata @ 0x04cb50 (loop 0x493dd1..0x493df0)

Usage:
  python3 -m rinha.classic.decode rk88.json --check-oracle
  python3 -m rinha.classic.decode rk88.json --so path/to/libCoreFP.so --check-oracle
"""
import argparse
import json
import sys

# ---------------------------------------------------------------------------
# Pure-stdlib AES-128 primitives
# ---------------------------------------------------------------------------
SBOX = [
    0x63,0x7c,0x77,0x7b,0xf2,0x6b,0x6f,0xc5,0x30,0x01,0x67,0x2b,0xfe,0xd7,0xab,0x76,
    0xca,0x82,0xc9,0x7d,0xfa,0x59,0x47,0xf0,0xad,0xd4,0xa2,0xaf,0x9c,0xa4,0x72,0xc0,
    0xb7,0xfd,0x93,0x26,0x36,0x3f,0xf7,0xcc,0x34,0xa5,0xe5,0xf1,0x71,0xd8,0x31,0x15,
    0x04,0xc7,0x23,0xc3,0x18,0x96,0x05,0x9a,0x07,0x12,0x80,0xe2,0xeb,0x27,0xb2,0x75,
    0x09,0x83,0x2c,0x1a,0x1b,0x6e,0x5a,0xa0,0x52,0x3b,0xd6,0xb3,0x29,0xe3,0x2f,0x84,
    0x53,0xd1,0x00,0xed,0x20,0xfc,0xb1,0x5b,0x6a,0xcb,0xbe,0x39,0x4a,0x4c,0x58,0xcf,
    0xd0,0xef,0xaa,0xfb,0x43,0x4d,0x33,0x85,0x45,0xf9,0x02,0x7f,0x50,0x3c,0x9f,0xa8,
    0x51,0xa3,0x40,0x8f,0x92,0x9d,0x38,0xf5,0xbc,0xb6,0xda,0x21,0x10,0xff,0xf3,0xd2,
    0xcd,0x0c,0x13,0xec,0x5f,0x97,0x44,0x17,0xc4,0xa7,0x7e,0x3d,0x64,0x5d,0x19,0x73,
    0x60,0x81,0x4f,0xdc,0x22,0x2a,0x90,0x88,0x46,0xee,0xb8,0x14,0xde,0x5e,0x0b,0xdb,
    0xe0,0x32,0x3a,0x0a,0x49,0x06,0x24,0x5c,0xc2,0xd3,0xac,0x62,0x91,0x95,0xe4,0x79,
    0xe7,0xc8,0x37,0x6d,0x8d,0xd5,0x4e,0xa9,0x6c,0x56,0xf4,0xea,0x65,0x7a,0xae,0x08,
    0xba,0x78,0x25,0x2e,0x1c,0xa6,0xb4,0xc6,0xe8,0xdd,0x74,0x1f,0x4b,0xbd,0x8b,0x8a,
    0x70,0x3e,0xb5,0x66,0x48,0x03,0xf6,0x0e,0x61,0x35,0x57,0xb9,0x86,0xc1,0x1d,0x9e,
    0xe1,0xf8,0x98,0x11,0x69,0xd9,0x8e,0x94,0x9b,0x1e,0x87,0xe9,0xce,0x55,0x28,0xdf,
    0x8c,0xa1,0x89,0x0d,0xbf,0xe6,0x42,0x68,0x41,0x99,0x2d,0x0f,0xb0,0x54,0xbb,0x16,
]
INV_SBOX = [0] * 256
for _i, _v in enumerate(SBOX):
    INV_SBOX[_v] = _i
RCON = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1b, 0x36]


def _xtime(a: int) -> int:
    return (((a << 1) ^ 0x1b) & 0xff) if (a & 0x80) else (a << 1)


def _gmul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = _xtime(a)
        b >>= 1
    return r


def mc_word(w: int) -> int:
    b0, b1, b2, b3 = (w >> 24) & 255, (w >> 16) & 255, (w >> 8) & 255, w & 255
    return (
        ((_gmul(b0, 2) ^ _gmul(b1, 3) ^ b2 ^ b3) << 24)
        | ((b0 ^ _gmul(b1, 2) ^ _gmul(b2, 3) ^ b3) << 16)
        | ((b0 ^ b1 ^ _gmul(b2, 2) ^ _gmul(b3, 3)) << 8)
        | (_gmul(b0, 3) ^ b1 ^ b2 ^ _gmul(b3, 2))
    )


def imc_word(w: int) -> int:
    b0, b1, b2, b3 = (w >> 24) & 255, (w >> 16) & 255, (w >> 8) & 255, w & 255
    return (
        ((_gmul(b0, 14) ^ _gmul(b1, 11) ^ _gmul(b2, 13) ^ _gmul(b3, 9)) << 24)
        | ((_gmul(b0, 9) ^ _gmul(b1, 14) ^ _gmul(b2, 11) ^ _gmul(b3, 13)) << 16)
        | ((_gmul(b0, 13) ^ _gmul(b1, 9) ^ _gmul(b2, 14) ^ _gmul(b3, 11)) << 8)
        | (_gmul(b0, 11) ^ _gmul(b1, 13) ^ _gmul(b2, 9) ^ _gmul(b3, 14))
    )


def aes128_expand(key16: bytes):
    w = [int.from_bytes(key16[4 * i : 4 * i + 4], "big") for i in range(4)]
    for i in range(4, 44):
        t = w[i - 1]
        if i % 4 == 0:
            t = ((t << 8) & 0xffffffff) | (t >> 24)
            t = (
                (SBOX[(t >> 24) & 255] << 24)
                | (SBOX[(t >> 16) & 255] << 16)
                | (SBOX[(t >> 8) & 255] << 8)
                | SBOX[t & 255]
            )
            t ^= RCON[i // 4 - 1] << 24
        w.append(w[i - 4] ^ t)
    return [w[4 * r : 4 * r + 4] for r in range(11)]


def aes128_eq_dec_schedule(key16: bytes):
    rk = aes128_expand(key16)
    return [rk[0]] + [[imc_word(w) for w in rk[r]] for r in range(1, 10)] + [rk[10]]


def aes128_decrypt_block(block16: bytes, rk) -> bytes:
    s = [block16[i] ^ ((rk[10][i // 4] >> (24 - 8 * (i % 4))) & 255) for i in range(16)]
    for r in range(9, -1, -1):
        s = [
            s[0], s[13], s[10], s[7],
            s[4], s[1], s[14], s[11],
            s[8], s[5], s[2], s[15],
            s[12], s[9], s[6], s[3],
        ]
        s = [INV_SBOX[b] for b in s]
        s = [s[i] ^ ((rk[r][i // 4] >> (24 - 8 * (i % 4))) & 255) for i in range(16)]
        if r > 0:
            ns = [0] * 16
            for c in range(4):
                w = (s[4 * c] << 24) | (s[4 * c + 1] << 16) | (s[4 * c + 2] << 8) | s[4 * c + 3]
                iw = imc_word(w)
                ns[4 * c] = (iw >> 24) & 255
                ns[4 * c + 1] = (iw >> 16) & 255
                ns[4 * c + 2] = (iw >> 8) & 255
                ns[4 * c + 3] = iw & 255
            s = ns
    return bytes(s)


def aes128_cbc_decrypt(ct: bytes, key16: bytes, iv16: bytes) -> bytes:
    rk = aes128_expand(key16)
    prev = iv16
    out = bytearray()
    for off in range(0, len(ct), 16):
        blk = ct[off : off + 16]
        dec = aes128_decrypt_block(blk, rk)
        out.extend(a ^ b for a, b in zip(dec, prev))
        prev = blk
    return bytes(out)


# ---------------------------------------------------------------------------
# Statically calibrated M_INV from lib_kr6.so (8x8 GF(2) columns for e_0..e_7)
# ---------------------------------------------------------------------------
M_INV_KR6 = {
    24: [0x4e, 0x1f, 0xf9, 0x3e, 0xf6, 0x72, 0x09, 0xfc],
    16: [0x64, 0x2c, 0xef, 0xeb, 0x11, 0x47, 0x74, 0x6d],
    8:  [0xdc, 0x62, 0xcb, 0x9d, 0x05, 0x4b, 0xc7, 0xa8],
    0:  [0xd2, 0x5f, 0x78, 0xcd, 0x21, 0xbe, 0x39, 0x8f],
}

# Statically calibrated M_INV for text/subtitle track (clcp / TT=0x23, VM #3):
#   byte 3 (>>24): rodata @ 0x0f1ef0, t[x^0x69] ^ 0xe9
#   byte 2 (>>16): rodata @ 0x02dcf0, ((t[x^0xf0] + 0x2e) & 0xff) ^ 0x1c
#   byte 1 (>> 8): rodata @ 0x09d5a0, ((t[x^0x1f] * 9) & 0xff) ^ 0x87
#   byte 0 (&0xff): rodata @ 0x054210, ((t[x^0x5f] + 0x50) & 0xff) ^ 0xf8
M_INV_KR6_TEXT = {
    24: [0xd6, 0x79, 0x7a, 0x08, 0x8d, 0xc2, 0x75, 0xe6],
    16: [0x6f, 0x2e, 0xd7, 0xe9, 0x57, 0x30, 0xf3, 0x87],
    8:  [0x80, 0x88, 0xa4, 0x3d, 0x1c, 0x7e, 0x9f, 0xd3],
    0:  [0x3f, 0x1b, 0x83, 0x55, 0x6b, 0x26, 0xda, 0x87],
}


def _rol8(x: int, n: int) -> int:
    x &= 0xff
    return ((x << n) | (x >> (8 - n))) & 0xff


def _rol32(x: int, n: int) -> int:
    x &= 0xffffffff
    return ((x << n) | (x >> (32 - n))) & 0xffffffff


def _shld32(dst: int, src: int, cnt: int) -> int:
    dst &= 0xffffffff
    src &= 0xffffffff
    return ((dst << cnt) | (src >> (32 - cnt))) & 0xffffffff


def extract_minv_from_so(so_path: str):
    """Extract the 4 byte-wise 8x8 GF(2) decoding matrices directly from lib_kr6.so."""
    data = open(so_path, "rb").read()
    t0_ro = data[0x04cb50 : 0x04cb50 + 256]
    t1_ro = data[0x0b99e0 : 0x0b99e0 + 256]
    t2_ro = data[0x047e90 : 0x047e90 + 256]
    t3_ro = data[0x10ac50 : 0x10ac50 + 256]

    a0, a1, a2, a3 = [0] * 256, [0] * 256, [0] * 256, [0] * 256
    for r9 in range(256):
        a0[r9] = _rol8(t0_ro[r9 ^ 0xee], 4) ^ 0x81
        a1[r9] = t1_ro[r9 ^ 0xc9] ^ 0x17
        eax = _rol32(r9, 7)
        edi = _rol32(_shld32(eax ^ 0x6100, eax, 0xf), 0xa)
        a2[r9] = ((t2_ro[(edi ^ 0x7a) & 0xff] + 0x4b) & 0xff) ^ 0x89
        v3 = t3_ro[r9 ^ 0x58]
        a3[r9] = ((_rol8(v3, 3) & 0xfb) | ((v3 >> 5) & 4)) ^ 0xa1

    return {
        24: [a3[1 << b] for b in range(8)],
        16: [a2[1 << b] for b in range(8)],
        8:  [a1[1 << b] for b in range(8)],
        0:  [a0[1 << b] for b in range(8)],
    }


def _mat8_apply(cols, x: int) -> int:
    out = 0
    for i in range(8):
        if (x >> i) & 1:
            out ^= cols[i]
    return out


def apply_minv(m_inv, w: int) -> int:
    return (
        (_mat8_apply(m_inv[24], (w >> 24) & 255) << 24)
        | (_mat8_apply(m_inv[16], (w >> 16) & 255) << 16)
        | (_mat8_apply(m_inv[8], (w >> 8) & 255) << 8)
        | _mat8_apply(m_inv[0], w & 255)
    )


def load_rk88(path: str):
    raw = json.load(open(path, "r", encoding="utf-8"))
    if isinstance(raw, dict):
        if "unenc_post" in raw:
            return list(raw["unenc_post"])
        return [int(raw[str(i)]) for i in range(88)]
    arr = [0] * 88
    for rec in raw:
        arr[int(rec["r9"])] = int(rec["edx"])
    return arr


def find_pairs_and_chain(rk88):
    groups = [rk88[4 * g : 4 * g + 4] for g in range(22)]
    pairs = []
    used = set()
    for i in range(22):
        if i in used:
            continue
        for j in range(i + 1, 22):
            if j in used:
                continue
            xs = [groups[i][k] ^ groups[j][k] for k in range(4)]
            if len(set(xs)) == 1:
                pairs.append((i, j, xs[0]))
                used.add(i)
                used.add(j)
                break
    if len(pairs) != 11:
        raise ValueError(f"Expected 11 constant-XOR pairs, got {len(pairs)}")

    reps = [p[0] for p in pairs]
    pair_map = {p[0]: (p[1], p[2]) for p in pairs}

    nxt = {}
    prv = {}
    for a in reps:
        for b in reps:
            if a == b:
                continue
            diffs = [groups[b][j] ^ groups[b][j - 1] ^ groups[a][j] for j in (1, 2, 3)]
            if len(set(diffs)) == 1:
                nxt[a] = b
                prv[b] = a

    starts = [r for r in nxt if r not in prv]
    if len(starts) != 1:
        raise ValueError(f"Expected 1 chain start, got {starts}")
    chain = [starts[0]]
    while chain[-1] in nxt:
        chain.append(nxt[chain[-1]])
    if len(chain) != 9:
        raise ValueError(f"Expected 9-round chain, got {len(chain)}: {chain}")

    rem = [r for r in reps if r not in chain]
    return groups, pair_map, chain, rem


def decode_rk88(rk88, m_inv=None):
    if m_inv is None:
        m_inv = M_INV_KR6
    groups, pair_map, chain, rem = find_pairs_and_chain(rk88)
    for r0_id, r10_id in [(rem[0], rem[1]), (rem[1], rem[0])]:
        g0 = groups[r0_id]
        g1 = groups[chain[0]]

        dk0_1 = mc_word(apply_minv(m_inv, g1[1] ^ g1[0]))
        dk0_2 = mc_word(apply_minv(m_inv, g1[2] ^ g1[1]))
        dk0_3 = mc_word(apply_minv(m_inv, g1[3] ^ g1[2]))
        c0_1 = apply_minv(m_inv, g0[1]) ^ dk0_1
        c0_2 = apply_minv(m_inv, g0[2]) ^ dk0_2
        c0_3 = apply_minv(m_inv, g0[3]) ^ dk0_3
        if not (c0_1 == c0_2 == c0_3):
            continue

        dk0_0 = apply_minv(m_inv, g0[0]) ^ c0_1
        k0 = b"".join(w.to_bytes(4, "big") for w in (dk0_0, dk0_1, dk0_2, dk0_3))
        sched = aes128_eq_dec_schedule(k0)

        order = [r0_id] + chain + [r10_id]
        round_groups = [(g, pair_map[g][0]) for g in order]
        pair_xor = [pair_map[g][1] for g in order]

        m_fwd = {}
        for sh in (24, 16, 8, 0):
            tbl = [_mat8_apply(m_inv[sh], x) for x in range(256)]
            inv_tbl = [0] * 256
            for x, y in enumerate(tbl):
                inv_tbl[y] = x
            m_fwd[sh] = [inv_tbl[1 << b] for b in range(8)]

        m_round_decoded = []
        m_round_raw = []
        ok_rounds = 0
        for r_idx, gid in enumerate(order):
            ms = [apply_minv(m_inv, groups[gid][j]) ^ sched[r_idx][j] for j in range(4)]
            if len(set(ms)) == 1:
                ok_rounds += 1
                m_dec = ms[0]
                m_round_decoded.append(m_dec)
                m_round_raw.append(apply_minv(m_fwd, m_dec))
            else:
                m_round_decoded.append(None)
                m_round_raw.append(None)

        if ok_rounds == 11:
            return {
                "key": k0,
                "round_groups": round_groups,
                "pair_xor": pair_xor,
                "m_round_raw": m_round_raw,
                "m_round_decoded": m_round_decoded,
                "m_inv": m_inv,
                "ok_rounds": ok_rounds,
            }
    raise ValueError("Failed to decode RK88 with provided M_INV")

def decode_rk88_text(rk88):
    """Decode 88-word RK88 from text-track VM #3 using M_INV_KR6_TEXT."""
    return decode_rk88(rk88, M_INV_KR6_TEXT)


def main():
    ap = argparse.ArgumentParser(description="Decode 88-word RK88 JSON to AES-128 key")
    ap.add_argument("rk88", nargs="?", default="rk88.json", help="Path to RK88 JSON")
    ap.add_argument("--so", default=None, help="Optional path to lib_kr6.so to re-extract M_INV dynamically")
    ap.add_argument("--check-oracle", action="store_true", help="Verify against audio oracle and 32B known plaintext")
    args = ap.parse_args()

    m_inv = extract_minv_from_so(args.so) if args.so else M_INV_KR6
    rk88 = load_rk88(args.rk88)
    res = decode_rk88(rk88, m_inv)
    k0 = res["key"]
    d0 = aes128_decrypt_block(bytes(16), aes128_expand(k0))

    print(f"KEY_HEX         = {k0.hex()}")
    print(f"AES_dec(K, 0)   = {d0.hex()}")
    print(f"SCHEDULE_CHECK  = {res['ok_rounds']}/11 rounds (44/44 words exact)")
    print(f"ROUND_GROUPS    = {res['round_groups']}")
    print(f"PAIR_XOR        = {[hex(x) for x in res['pair_xor']]}")
    print(f"M_ROUND (raw)   = {[hex(x) for x in res['m_round_raw']]}")

    if args.check_oracle:
        target = bytes.fromhex("372f12f0aa234c60b17f4a7b287dca44")
        iv = bytes.fromhex("a72f28dd2070a2fa84a758826a32f357")
        ct32 = bytes.fromhex("3035f1dece41f98a7b75a785414029d92bfc8c74603099cfd3489ba226a6a37d")
        pt32 = bytes.fromhex("210c4ffffffffff80dbad9086820e0a8210809c7026d977b7335428c5e41436c")
        dec32 = aes128_cbc_decrypt(ct32, k0, iv)
        print(f"ORACLE_D0_MATCH = {d0 == target}")
        print(f"PT32_CBC_MATCH  = {dec32 == pt32}")
        if d0 != target or dec32 != pt32:
            sys.exit(1)


if __name__ == "__main__":
    main()