"""Device identity, KEY1 derivation, and 3-pass AES-128-CBC contentKey unwrapping."""

from __future__ import annotations

import hashlib
import os
from dataclasses import dataclass

from . import aes, prf
from .constants import (
    C_MAT,
    DEFAULT_CERT_OID_PART2,
    KEY1_SALT,
    FAIRPLAY_CERT_OID_DER,
    IV1,
    IV2A,
    IV2B,
    K1,
    K16,
    K64,
    SEC16,
)
from .contentkey import ContentKey
from .errors import IdentityError, UnwrapError

__all__ = [
    "DeviceIdentity",
    "UnwrappedContentKey",
    "extract_cert_oid",
    "derive_key1",
    "unwrap_content_key",
]


@dataclass(frozen=True)
class DeviceIdentity:
    """Device key material used to derive KEY1 for unwrapping a contentKey.

    Fields:
      - device_id: device_infos[8] string/bytes (8..80 bytes), fed to the
        two-stage PRF to obtain the 18-byte tail1.
      - cert_part2: 20-byte FairPlay leaf certificate OID
        1.2.840.113635.100.6.13.1.3 payload [1:21].
    """

    device_id: bytes
    cert_part2: bytes

    def __post_init__(self) -> None:
        if not 8 <= len(self.device_id) <= 80:
            raise IdentityError(
                f"device_id must be 8..80 bytes, got {len(self.device_id)}"
            )
        if len(self.cert_part2) != 20:
            raise IdentityError(
                f"cert_part2 must be 20 bytes, got {len(self.cert_part2)}"
            )

    @classmethod
    def load(
        cls,
        *,
        device_id: str | bytes | None = None,
        cert_part2: str | bytes | None = None,
        cert_path: str | os.PathLike[str] | None = None,
    ) -> "DeviceIdentity":
        if device_id is None:
            raise IdentityError(
                "device identity required: pass device_id (device_infos[8], 8..80 bytes)"
            )

        if isinstance(device_id, str):
            dev = device_id.encode("ascii")
        else:
            dev = bytes(device_id)

        if cert_part2 is not None:
            if isinstance(cert_part2, str):
                try:
                    oid = bytes.fromhex(cert_part2.strip())
                except ValueError as exc:
                    raise IdentityError(f"cert_part2 must be valid hex: {exc}") from exc
            else:
                oid = bytes(cert_part2)
        elif cert_path is not None:
            oid = extract_cert_oid(cert_path)
        else:
            oid = DEFAULT_CERT_OID_PART2

        return cls(device_id=dev, cert_part2=oid)


def extract_cert_oid(source: bytes | bytearray | str | os.PathLike[str]) -> bytes:
    """Extract the 20-byte FairPlay extension payload from a DER certificate."""
    if isinstance(source, (bytes, bytearray)):
        der = bytes(source)
    elif isinstance(source, (str, os.PathLike)):
        with open(source, "rb") as fh:
            der = fh.read()
    else:
        raise IdentityError("certificate must be DER bytes or a file path")

    idx = der.rfind(FAIRPLAY_CERT_OID_DER)
    if idx < 0:
        raise IdentityError("FairPlay cert OID 1.2.840.113635.100.6.13.1.3 not found")
    p = idx + len(FAIRPLAY_CERT_OID_DER)
    if p + 2 <= len(der) and der[p] == 0x01 and der[p + 1] == 0x01:
        p += 3  # skip X.509 Extension.critical BOOLEAN
    if p + 2 > len(der) or der[p] != 0x04:
        raise IdentityError("expected OCTET STRING (0x04) after FairPlay cert OID")
    ext_len = der[p + 1]
    value = der[p + 2 : p + 2 + ext_len]
    if len(value) < 21:
        raise IdentityError(f"FairPlay cert extension payload too short: {len(value)}")
    return value[1:21]


def derive_key1(identity: DeviceIdentity, tail1: bytes | None = None) -> bytes:
    """Compute the 16-byte outer unwrap key KEY1 from device identity."""
    if tail1 is None:
        tail1 = prf.derive_tail1(identity.device_id)
    sha1_1 = hashlib.sha1(tail1 + identity.cert_part2).digest()
    return hashlib.sha1(SEC16 + KEY1_SALT + sha1_1).digest()[:16]


@dataclass(frozen=True)
class UnwrappedContentKey:
    """Unwrapped intermediates from a 452-byte contentKey."""

    key1: bytes
    key2: bytes
    key3: bytes
    plain: bytes
    iv: bytes
    skd_uri: str
    mat16: bytes
    mat16_67: bytes
    b1: bytes


def _xor(left: bytes, right: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(left, right))


def _unmask(chunk: bytes, mask: bytes) -> bytes:
    return bytes((a ^ 0x01) ^ b for a, b in zip(chunk, mask))


def _parse_skd_uri(plain: bytes) -> str:
    pos = plain.find(b"skd://")
    if pos < 0:
        return ""
    if pos >= 2:
        length = int.from_bytes(plain[pos - 2 : pos], "big")
        if 6 <= length <= 128 and pos + length <= len(plain):
            cand = plain[pos : pos + length]
            if all(0x20 <= b < 0x7F for b in cand):
                return cand.decode("ascii")
    end = pos
    while end < min(len(plain), pos + 128) and 0x20 <= plain[end] < 0x7F:
        end += 1
    return plain[pos:end].decode("ascii", "replace")


def unwrap_content_key(
    ck: ContentKey,
    key1: bytes,
    *,
    strict: bool = True,
) -> UnwrappedContentKey:
    """Run the 3-pass AES-128-CBC unwrap and prepare the 90-byte kernel inputs."""
    if len(key1) != 16:
        raise IdentityError(f"KEY1 must be 16 bytes, got {len(key1)}")
    body = ck.body
    stage1 = aes.cbc_decrypt(key1, IV1, body)
    key2 = stage1[-16:]
    key3 = aes.cbc_decrypt(key2, IV2A, stage1[:16])
    plain = aes.cbc_decrypt(key3, IV2B, stage1[16:-16])

    if strict:
        valid_tlv = (
            len(plain) >= 0x83
            and plain[0x20:0x23] == b"\x05\x00\x17"
            and plain[0x3A:0x3D] == b"\x06\x00\x10"
            and plain[0x4D:0x50] == b"\x11\x00\x33"
        )
        if not valid_tlv:
            raise UnwrapError(
                "unwrapped contentKey failed TLV structure check — "
                "check that device_id and cert match this contentKey"
            )

    iv = plain[0x3D:0x4D]  # TLV 0x06 (16 B): plaintext AES-128-CBC IV
    skd_uri = _parse_skd_uri(plain)
    mat16 = _xor(key3, C_MAT)
    mat16_67 = _unmask(plain[0x50:0x80], K16) + _unmask(plain[0x80:0x83], K64)
    b1 = _unmask(plain[0x23:0x3A], K1)

    return UnwrappedContentKey(
        key1=bytes(key1),
        key2=key2,
        key3=key3,
        plain=plain,
        iv=iv,
        skd_uri=skd_uri,
        mat16=mat16,
        mat16_67=mat16_67,
        b1=b1,
    )
