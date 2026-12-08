"""Classic video track key derivation: d98 -> RK88 -> AES-128 key.

Pure Python 3 standard library only: no third-party packages, no native
library, no debugger.

Usage:
  python3 -m rinha.classic.video --d98 d98.bin
  python3 -m rinha.classic.video --rk88 rk88.json
  python3 -m rinha.classic.video <data_dir> [--d98 <d98.bin>]
  python3 -m rinha.classic.video --self-test
"""
import argparse
import hashlib
import hmac
import json
import os
import struct
import sys

# ---------------------------------------------------------------------------
# Standard AES-128 primitives (pure stdlib)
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
        # InvShiftRows
        s = [
            s[0], s[13], s[10], s[7],
            s[4], s[1], s[14], s[11],
            s[8], s[5], s[2], s[15],
            s[12], s[9], s[6], s[3],
        ]
        # InvSubBytes
        s = [INV_SBOX[b] for b in s]
        # AddRoundKey
        s = [s[i] ^ ((rk[r][i // 4] >> (24 - 8 * (i % 4))) & 255) for i in range(16)]
        # InvMixColumns (rounds 9..1)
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
    assert len(ct) % 16 == 0 and len(key16) == 16 and len(iv16) == 16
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
# Closed M1 / M2 / M3 (input unpacking & validation)
# ---------------------------------------------------------------------------
HMAC_KEY_SIDS = bytes.fromhex("7038ae3a48e0d543eb69fe641e71bba8")
K_ADI = bytes.fromhex("70d3099a5561113744f095350f358a5c")


def verify_ic_info_sids(sids_raw: bytes) -> bool:
    if len(sids_raw) != 1413:
        raise ValueError(f"Unexpected IC-Info.sids size: {len(sids_raw)}")
    computed = hmac.new(HMAC_KEY_SIDS, sids_raw[:0x571], hashlib.sha1).digest()
    return hmac.compare_digest(computed, sids_raw[0x571:])


def unpack_adi_and_mid(adi_raw: bytes):
    if len(adi_raw) != 515:
        raise ValueError(f"Unexpected adi.pb size: {len(adi_raw)}")
    ver, devid_len = struct.unpack_from(">II", adi_raw, 0)
    if ver != 1 or devid_len != 39:
        raise ValueError(f"Unexpected adi.pb header: ver={ver}, devid_len={devid_len}")
    body = adi_raw[8 + devid_len :]
    iv, ct, tag = body[:16], body[16:448], body[448:]
    plain432 = aes128_cbc_decrypt(ct, K_ADI, iv)
    pver, _, plen = struct.unpack_from(">III", plain432, 0)
    dsid_len = struct.unpack_from(">I", plain432, 0x10)[0]
    mid_len = struct.unpack_from(">I", plain432, 0x20)[0]
    if pver != 1 or plen != 420 or dsid_len != 8 or mid_len != 60:
        raise ValueError("Unexpected plain432 TLV structure")
    return {
        "devid": adi_raw[8 : 8 + devid_len],
        "iv": iv,
        "tag": tag,
        "plain432": plain432,
        "mid60": plain432[0x24 : 0x24 + mid_len],
    }


def parse_sinf2_fields(sinf2_raw: bytes):
    if len(sinf2_raw) < 0x3b9:
        raise ValueError(f"sinf2.der too short: {len(sinf2_raw)}")
    return {
        "sinf_iv": sinf2_raw[0x399:0x3a9],
        "sinf_body": sinf2_raw[0x3a9:],
    }


# ---------------------------------------------------------------------------
# Closed Mainline A: d98 (320 B) -> E_file -> RK88 (88 words) -> DK[0..10] -> K0
# ---------------------------------------------------------------------------
# Round order R0..R10 mapped to (copy0_group, copy1_group) in the 22-group RK88 table.
ROUND_GROUPS = [
    (9, 4), (15, 13), (6, 14), (3, 21), (18, 17), (20, 16),
    (7, 0), (8, 11), (12, 1), (19, 2), (10, 5),
]

# Universal per-round XOR masks for copy0 (R0..R10) and copy0^copy1 deltas (R0..R10).
M_ROUND = [
    0x059e3f69, 0x1290169e, 0xd0ce3065, 0x85b0ec93,
    0xa8e46f29, 0x3bfb2b2b, 0xf94ec1ee, 0xb9578f88,
    0xf9e12f77, 0x1144de06, 0xc9e21518,
]
PAIR_XOR = [
    0x9ee581dc, 0xfd94fbcf, 0x7d720884, 0xdcbb23e0,
    0xfad60ac7, 0xd9089871, 0xdde1442d, 0x9e1f244e,
    0x0472d773, 0x4aaa569f, 0x817b3681,
]

# Universal per-byte 8x8 GF(2) inverse encoding matrices M_k^{-1} (columns for e_0..e_7):
#   DK[r][j].b_k = M_INV[8*k]( (RK88_copy0[r][j] ^ M_ROUND[r]).b_k )
M_INV = {
    24: [0xff, 0x9c, 0x5c, 0xcb, 0x6e, 0xf5, 0x7a, 0xc3],
    16: [0xa6, 0xac, 0xe6, 0x29, 0x59, 0x68, 0x27, 0x76],
    8:  [0x30, 0x27, 0x08, 0xf9, 0xb1, 0x29, 0x0a, 0xc2],
    0:  [0x32, 0xf1, 0x8a, 0x18, 0x1b, 0xb9, 0x26, 0x09],
}

# Universal 44-word mask G[r][j] linking paired d98 words to E_file^{-1}(U[r][j]):
#   X[r][j] = bswap32(d98[w0(r,j)] ^ d98[w1(r,j)]) ^ G[r][j]
#   U[r][j] = E_file(X[r][j])  (byte-wise uniform 8x8 matrix E_file)
G_MASK = [
    [0xc0fdde6b, 0x07e3c504, 0x70a66e7e, 0x74f9508f],
    [0x0dbc103d, 0x02a5aecd, 0x9d9306d7, 0xecafddcd],
    [0xf6eee087, 0xfaf99d98, 0xf49610f1, 0x05a81b8d],
    [0x20dec17c, 0xe1cc9c7d, 0x2db16f4e, 0xac76bb0a],
    [0x34a1fff9, 0x190dbb71, 0x89fc453d, 0x4af1f57e],
    [0x2cefe866, 0xdce8585b, 0x5c0dd6f6, 0x42d0e1e1],
    [0xe3b3b1e6, 0x98a68a27, 0xfc33d3f1, 0x9466aff7],
    [0x37326eed, 0x60c62faf, 0xf814634d, 0xfda73acb],
    [0x9f6a74e8, 0xf269f9ef, 0xa699d8a4, 0xcad159a2],
    [0x6ef50f79, 0x0fd51d3f, 0xbf51e6f5, 0xaeabaa75],
    [0x859f1aec, 0xc145b693, 0xf7629780, 0xb4f2fdfe],
]


def _bswap32(w: int) -> int:
    return ((w & 0xff) << 24) | ((w & 0xff00) << 8) | ((w & 0xff0000) >> 8) | ((w >> 24) & 0xff)


def _mat8_apply(cols, x: int) -> int:
    out = 0
    for i in range(8):
        if (x >> i) & 1:
            out ^= cols[i]
    return out


def _apply_uniform8(cols, w: int) -> int:
    return (
        (_mat8_apply(cols, (w >> 24) & 255) << 24)
        | (_mat8_apply(cols, (w >> 16) & 255) << 16)
        | (_mat8_apply(cols, (w >> 8) & 255) << 8)
        | _mat8_apply(cols, w & 255)
    )


def _apply_diag8(mats_by_shift, w: int) -> int:
    return (
        (_mat8_apply(mats_by_shift[24], (w >> 24) & 255) << 24)
        | (_mat8_apply(mats_by_shift[16], (w >> 16) & 255) << 16)
        | (_mat8_apply(mats_by_shift[8], (w >> 8) & 255) << 8)
        | _mat8_apply(mats_by_shift[0], w & 255)
    )


def d98_pair_indices(r: int, j: int):
    w0 = 4 + (10 - r) * 4 + j
    if r >= 7:
        w1 = 48 + (10 - r) * 4 + j
    elif r <= 1:
        w1 = 64 + (1 - r) * 4 + j
    else:
        w1 = 76 + j
    return w0, w1


def d98_to_x44(d98_bytes: bytes):
    if len(d98_bytes) < 320:
        raise ValueError(f"d98 must be >=320 bytes, got {len(d98_bytes)}")
    dw = [struct.unpack_from("<I", d98_bytes, 4 * w)[0] for w in range(80)]
    return [
        [_bswap32(dw[d98_pair_indices(r, j)[0]] ^ dw[d98_pair_indices(r, j)[1]]) ^ G_MASK[r][j] for j in range(4)]
        for r in range(11)
    ]


def solve_e_from_d98(d98_bytes: bytes):
    """Algebraically recover the unique 8x8 GF(2) matrix E_file from d98 alone.

    Uses the 192 homogeneous GF(2) linear equations from AES boundaries:
      - R0 -> R1:  MC(DK[1])[j] ^ DK[0][j] ^ MC(DK[1])[j-1] == 0  (j=1..3, 96 bits)
      - R9 -> R10: DK[10][j] ^ MC(DK[9])[j] ^ DK[10][j-1] == 0    (j=1..3, 96 bits)
    Valid inputs yield nullspace_dim == 1 and 44/44 AES-128 key schedule self-consistency.
    """
    X = d98_to_x44(d98_bytes)
    cols_192 = []
    for col in range(8):
        for row in range(8):
            e_basis = [0] * 8
            e_basis[col] = 1 << row
            dk0 = [_apply_diag8(M_INV, _apply_uniform8(e_basis, X[0][j])) for j in range(4)]
            dk1 = [_apply_diag8(M_INV, _apply_uniform8(e_basis, X[1][j])) for j in range(4)]
            dk9 = [_apply_diag8(M_INV, _apply_uniform8(e_basis, X[9][j])) for j in range(4)]
            dk10 = [_apply_diag8(M_INV, _apply_uniform8(e_basis, X[10][j])) for j in range(4)]
            k1 = [mc_word(w) for w in dk1]
            k9 = [mc_word(w) for w in dk9]
            eqs = [k1[j] ^ dk0[j] ^ k1[j - 1] for j in range(1, 4)] + [
                dk10[j] ^ k9[j] ^ dk10[j - 1] for j in range(1, 4)
            ]
            packed = 0
            for idx, w in enumerate(eqs):
                packed |= w << (32 * idx)
            cols_192.append(packed)

    rows = [[(cols_192[c] >> r) & 1 for c in range(64)] for r in range(192)]
    piv = 0
    piv_cols = []
    for c in range(64):
        f = next((r for r in range(piv, 192) if rows[r][c]), None)
        if f is None:
            continue
        rows[piv], rows[f] = rows[f], rows[piv]
        for r in range(192):
            if r != piv and rows[r][c]:
                for k in range(c, 64):
                    rows[r][k] ^= rows[piv][k]
        piv_cols.append(c)
        piv += 1

    free_cols = [c for c in range(64) if c not in piv_cols]
    basis = []
    for fc in free_cols:
        vec = [0] * 64
        vec[fc] = 1
        for idx, pc in enumerate(piv_cols):
            vec[pc] = rows[idx][fc]
        basis.append([sum(vec[col * 8 + row] << row for row in range(8)) for col in range(8)])

    if not basis or len(basis) > 12:
        raise ValueError(f"Unexpected nullspace dimension for E_file: {len(basis)}")

    matches = []
    for mask in range(1, 1 << len(basis)):
        e_cand = [0] * 8
        for bi in range(len(basis)):
            if (mask >> bi) & 1:
                for c in range(8):
                    e_cand[c] ^= basis[bi][c]
        dk = [[_apply_diag8(M_INV, _apply_uniform8(e_cand, X[r][j])) for j in range(4)] for r in range(11)]
        k0 = b"".join(w.to_bytes(4, "big") for w in dk[0])
        if dk == aes128_eq_dec_schedule(k0):
            matches.append((e_cand, k0, dk))
    if len(matches) != 1:
        raise ValueError(f"Expected 1 valid AES-128 solution for E_file, got {len(matches)}")
    return matches[0][0], matches[0][1], matches[0][2], len(basis)


def d98_to_rk88(d98_bytes: bytes, e_cols=None):
    X = d98_to_x44(d98_bytes)
    if e_cols is None:
        e_cols, _, _, _ = solve_e_from_d98(d98_bytes)
    rk88 = [0] * 88
    for r, (g0, g1) in enumerate(ROUND_GROUPS):
        for j in range(4):
            v0 = _apply_uniform8(e_cols, X[r][j]) ^ M_ROUND[r]
            rk88[4 * g0 + j] = v0
            rk88[4 * g1 + j] = v0 ^ PAIR_XOR[r]
    return rk88


def load_rk88_json(path: str):
    recs = json.load(open(path, "r", encoding="utf-8"))
    if isinstance(recs, dict) and "unenc_post" in recs:
        return list(recs["unenc_post"])
    arr = [0] * 88
    for rec in recs:
        arr[rec["r9"]] = rec["edx"]
    return arr


def rk88_to_k0(rk88_words):
    if len(rk88_words) != 88:
        raise ValueError(f"Expected 88 RK words, got {len(rk88_words)}")
    dk = []
    for r, (g0, g1) in enumerate(ROUND_GROUPS):
        row = []
        for j in range(4):
            v0 = rk88_words[4 * g0 + j]
            v1 = rk88_words[4 * g1 + j]
            if (v0 ^ v1) != PAIR_XOR[r]:
                raise ValueError(f"RK88 pair_xor mismatch at R{r}[{j}]")
            row.append(_apply_diag8(M_INV, v0 ^ M_ROUND[r]))
        dk.append(row)
    k0 = b"".join(w.to_bytes(4, "big") for w in dk[0])
    if dk != aes128_eq_dec_schedule(k0):
        raise ValueError("Decoded 44-word DK failed AES-128 key schedule self-consistency")
    return k0, dk


def d98_to_k0(d98_bytes: bytes):
    e_cols, k0, dk, null_dim = solve_e_from_d98(d98_bytes)
    rk88 = d98_to_rk88(d98_bytes, e_cols)
    k0_check, _ = rk88_to_k0(rk88)
    assert k0 == k0_check
    return k0, e_cols, rk88, null_dim


# d80: a fixed 384-byte buffer that does not depend on the sample. Four sinf2
# samples all yield 320/320 identical d98 bytes from this constant.
D80_CONST_HEX = (
    "3f6fec3ebff9190a42903e7af3d2398439232a3c9fce1d84b848bb3b97df847874c7f0e97582830120cf169fc037b831"
    "11dafe082fe916b3b3170011cb7fae8a054e0d36a13660a6eac52c5d138fee60d3de2654174bcf1fd235d9db8b9a8ff0"
    "54a60ca2e623e2dc757f31e4cc547435f62c491317d02bc7f8d149d1f9b0b596aa98e1e428faa88f4330a69d66d20339"
    "55f1f4c3a05159a0d22d9c498e05437c91ee58d194f133084001ed7f77d8ec6f142b1c921edc82047b227c139af8bc39"
    "6e716a5edc4221cacc8f6cb99355cb056f7b1de56573aa8dfc8eaa03cea6bd2de7cd46847bdc8e919e6104e354a59767"
    "39f2d1f12d0ba9c64e940fc5bbac712625eb1e0321fb38cace7861577a644e4a44b546446c05e92f900a82021b805733"
    "7aa5c5fdabcc86d9cea0ff82ef3ee3417932b3702f4d2abda49ad937442017ab3b422215596425ff92810d367f521944"
    "6106a57df8c27c04648f43c720660b1c6b2147e226c1b5d3f05e38d25562f955c10f884d25eb5a8106bbeada7942737b"
)

def derive_d98(adi_info: dict, sinf_info: dict, sids_raw: bytes) -> bytes:
    """Reduce sinf2 to the 320-byte d98 buffer.

    Measured behaviour:

        d98 = VM(d80_const, sinf2[0x399..0x3a9], sinf2[0x3a9..0x4e9])

    - d80_const is a fixed 384-byte buffer that does not depend on the sample:
      four different sinf2 inputs all produce the same 320/320 d98 bytes.
    - adi.pb and IC-Info.sids are not used; the VM only reads these buffers.
    - The VM is the 105-opcode, 200289-step flattened interpreter from the
      shared library, reproduced here in pure Python. 900 intermediate states
      and the 320-byte output match the real run byte for byte.

    ``adi_info`` and ``sids_raw`` are accepted for call-site symmetry and are
    currently ignored.
    """
    from . import video_vm as vm

    iv = sinf_info["sinf_iv"]
    body = sinf_info["sinf_body"]
    slot198 = bytes(iv) + bytes(512 - len(iv))
    d80_const = bytes.fromhex(D80_CONST_HEX)
    d98, _da0, _rk, _steps, _end, _seen = vm.run_vm(slot198, bytes(body), d80_const + bytes(512 - len(d80_const)))
    if d98 is None or len(d98) < 320:
        raise RuntimeError("VM did not produce a d98 buffer")
    return bytes(d98[:320])


# ---------------------------------------------------------------------------
# Self-test & CLI
# ---------------------------------------------------------------------------
def run_self_test(repo_root: str) -> int:
    art = os.path.join(repo_root, "artifacts")
    valid_cases = [
        ("480p",  "r54_m4_d98_512.bin",             "r54_m4_plain88.json"),
        ("hdmv",  "r54_m4_valid_hdmv_t1_d98.bin",   "r54_m4_valid_hdmv_t1_rk88.json"),
        ("1080p", "r54_m4_valid_1080p_t1_d98.bin",  "r54_m4_valid_1080p_t1_rk88.json"),
        ("SDMV",  "r54_m4_valid_SDMV_t1_d98.bin",   "r54_m4_valid_SDMV_t1_rk88.json"),
    ]
    checked = 0
    for tag, d98_f, rk_f in valid_cases:
        d98_p = os.path.join(art, d98_f)
        rk_p = os.path.join(art, rk_f)
        if not (os.path.exists(d98_p) and os.path.exists(rk_p)):
            continue
        d98 = open(d98_p, "rb").read()
        rk_actual = load_rk88_json(rk_p)
        k0_d98, e_cols, rk_pred, null_dim = d98_to_k0(d98)
        k0_rk, _ = rk88_to_k0(rk_actual)
        assert k0_d98 == k0_rk, f"{tag}: K0 mismatch between d98 and RK88 paths"
        assert rk_pred == rk_actual, f"{tag}: 88-word RK88 reconstruction mismatch"
        checked += 1
        print(f"[PASS] {tag:5s}: null_dim={null_dim} RK88=88/88 AES=44/44 E={bytes(e_cols).hex()} K0={k0_d98.hex()}")

    # Also verify perturbed d98 -> RK88 reconstruction with known perturbed E matrices
    perturb_cases = [
        ("p399_1", "r54_m4_d98_ivflip.bin",    "r54_m4_run_p399.json", [0x13,0x0e,0xa8,0x61,0x98,0x8a,0x84,0xaa]),
        ("p3a9_1", "r54_m4_d98_body0flip.bin", "r54_m4_run_p3a9.json", [0x1f,0xa1,0x78,0xff,0x45,0x26,0x26,0x9c]),
    ]
    for tag, d98_f, rk_f, e_cols in perturb_cases:
        d98_p = os.path.join(art, d98_f)
        rk_p = os.path.join(art, rk_f)
        if not (os.path.exists(d98_p) and os.path.exists(rk_p)):
            continue
        rk_pred = d98_to_rk88(open(d98_p, "rb").read(), e_cols)
        rk_actual = load_rk88_json(rk_p)
        assert rk_pred == rk_actual, f"{tag}: perturbed RK88 mismatch"
        print(f"[PASS] {tag:6s}: perturbed RK88=88/88 exact")

    print(f"SELF-TEST PASS ({checked} independent valid fixtures verified end-to-end)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Offline K0 derivation (M1/M2/M3 + Mainline A d98->RK88->K0)")
    ap.add_argument("data_dir", nargs="?", help="Directory containing adi.pb, sinf2.der, IC-Info.sids")
    ap.add_argument("--d98", help="Path to 320-byte d98 intermediate buffer")
    ap.add_argument("--rk88", help="Path to 88-word RK88 JSON (plain88 or rk88 format)")
    ap.add_argument("--self-test", action="store_true", help="Run cross-validation suite across stored fixtures")
    args = ap.parse_args()

    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if args.self_test:
        return run_self_test(repo_root)

    if args.rk88:
        k0, _ = rk88_to_k0(load_rk88_json(args.rk88))
        print(k0.hex())
        return 0

    if args.data_dir:
        sids_raw = open(os.path.join(args.data_dir, "IC-Info.sids"), "rb").read()
        adi_raw = open(os.path.join(args.data_dir, "adi.pb"), "rb").read()
        sinf2_raw = open(os.path.join(args.data_dir, "sinf2.der"), "rb").read()
        if not verify_ic_info_sids(sids_raw):
            raise SystemExit("M1 failed: IC-Info.sids HMAC-SHA1 mismatch")
        adi_info = unpack_adi_and_mid(adi_raw)
        sinf_info = parse_sinf2_fields(sinf2_raw)
        print(f"[M1] IC-Info.sids HMAC-SHA1: PASS")
        print(f"[M2/M3] adi.pb unpacked, MID(60B): {adi_info['mid60'].hex()[:32]}...")
        print(f"[sinf2] sinf_iv={sinf_info['sinf_iv'].hex()} body_len={len(sinf_info['sinf_body'])}")
        d98_path = args.d98 or os.path.join(args.data_dir, "d98.bin")
        if os.path.exists(d98_path):
            d98_bytes = open(d98_path, "rb").read()
        else:
            d98_bytes = derive_d98(adi_info, sinf_info, sids_raw)
        k0, _, _, _ = d98_to_k0(d98_bytes)
        print(k0.hex())
        return 0

    if args.d98:
        d98_bytes = open(args.d98, "rb").read()
        k0, _, _, _ = d98_to_k0(d98_bytes)
        print(k0.hex())
        return 0

    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())