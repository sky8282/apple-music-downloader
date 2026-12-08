"""Top-level AES-128-CBC Key and IV extraction API.

The container length is not a reliable classifier: Apple Music issues both
452-byte (00 05 01 c0) and 468-byte (00 05 01 d0) content keys for real
tracks, and the 468-byte form also carries ordinary per-song URIs. The only
stable classifier is the key URI inside the unwrapped payload, so every key
is unwrapped first and labelled afterwards.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

from .constants import PREFETCH_IV, PREFETCH_KEY, PREFETCH_KEY_URI
from .contentkey import ContentKey
from .kernel import derive_aes_key
from .unwrap import DeviceIdentity, derive_key1, unwrap_content_key

__all__ = [
    "KeyResult",
    "is_prefetch_uri",
    "prefetch_key_iv",
    "extract",
]

_PREFETCH_URI_SUFFIX = "/p000000000/s1/e1"


def is_prefetch_uri(uri: str | None) -> bool:
    """True when a decrypted key URI is the global prefetch placeholder."""
    if not uri:
        return False
    return uri.rstrip("/").lower().endswith(_PREFETCH_URI_SUFFIX)


@dataclass(frozen=True)
class KeyResult:
    """Extracted standard AES-128-CBC key and IV.

    Attributes:
        key: 16-byte AES-128 key.
        iv: 16-byte CBC IV.
        kind: "content" for a per-track key, "prefetch" for the global
            prefetch placeholder.
        skd_uri: key URI recovered from the unwrapped payload.
        sel: selector reported by the kernel, when known.
        variant: container variant of the input, "compact" (452 B) or
            "extended" (468 B).
        verified: True when (key, iv) were derived from the unwrapped payload;
            False when they are the prefetch placeholder returned as a
            fallback because the payload could not be unwrapped.
    """

    key: bytes
    iv: bytes
    kind: str
    skd_uri: str = ""
    sel: int | None = None
    variant: str = "compact"
    verified: bool = True

    @property
    def key_hex(self) -> str:
        return self.key.hex()

    @property
    def iv_hex(self) -> str:
        return self.iv.hex()

    def to_dict(self) -> dict[str, object]:
        out: dict[str, object] = {
            "kind": self.kind,
            "key": self.key_hex,
            "iv": self.iv_hex,
            "variant": self.variant,
            "verified": self.verified,
        }
        if self.skd_uri:
            out["skd_uri"] = self.skd_uri
        if self.sel is not None:
            out["sel"] = self.sel
        return out


def prefetch_key_iv() -> KeyResult:
    """Return the global default AES-128-CBC key and IV for prefetch segments."""
    return KeyResult(
        key=PREFETCH_KEY,
        iv=PREFETCH_IV,
        kind="prefetch",
        skd_uri=PREFETCH_KEY_URI,
        sel=None,
        variant="extended",
        verified=True,
    )


def extract(
    content_key,
    *,
    device_id: str | bytes | None = None,
    cert_part2: str | bytes | None = None,
    cert_path: str | os.PathLike[str] | None = None,
    identity: DeviceIdentity | None = None,
    key1: str | bytes | None = None,
    strict: bool = True,
) -> KeyResult:
    """Extract standard AES-128-CBC (key, iv) directly from a contentKey.

    The payload is always unwrapped first; the key URI it carries decides the
    label. A payload whose URI is skd://itunes.apple.com/P000000000/s1/e1 is
    the prefetch placeholder, everything else is a per-track key.

    A 468-byte key that cannot be unwrapped (for example because the device
    identity is unknown) falls back to the prefetch constants with
    verified=False; a 452-byte key never falls back and raises instead.
    """
    ck = ContentKey.parse(content_key)

    if key1 is not None:
        k1 = bytes.fromhex(key1.strip()) if isinstance(key1, str) else bytes(key1)
    else:
        ident = identity or DeviceIdentity.load(
            device_id=device_id,
            cert_part2=cert_part2,
            cert_path=cert_path,
        )
        k1 = derive_key1(ident)

    try:
        uw = unwrap_content_key(ck, k1, strict=strict)
    except Exception:
        if ck.variant == "extended":
            return KeyResult(
                key=PREFETCH_KEY,
                iv=PREFETCH_IV,
                kind="prefetch",
                skd_uri=PREFETCH_KEY_URI,
                sel=None,
                variant=ck.variant,
                verified=False,
            )
        raise

    uri = uw.skd_uri or ""
    kind = "prefetch" if is_prefetch_uri(uri) else "content"

    try:
        aes_key, sel = derive_aes_key(uw.mat16, uw.mat16_67, uw.b1)
    except Exception:
        if kind == "prefetch":
            return KeyResult(
                key=PREFETCH_KEY,
                iv=PREFETCH_IV,
                kind=kind,
                skd_uri=uri,
                sel=None,
                variant=ck.variant,
                verified=False,
            )
        raise

    return KeyResult(
        key=aes_key,
        iv=uw.iv,
        kind=kind,
        skd_uri=uri,
        sel=sel,
        variant=ck.variant,
        verified=True,
    )
