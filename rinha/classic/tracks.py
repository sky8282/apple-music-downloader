"""Classic (sinf/sinf2) per-track AES-128 key and IV.

rinha derives key material only; it never decrypts media.

The IV is the 16-byte plaintext of the last `04 10` OCTET STRING in sinf2.
A sinf2 blob can hold several `04 10` pairs because nested boxes match by
accident, so the last occurrence is the real one.
"""
from __future__ import annotations

from . import audio, text, video

__all__ = ["derive_track_key_iv", "iv_from_sinf2"]

_IV_TAG = b"\x04\x10"
_TEXT_ALIASES = frozenset({"text", "subtitle", "clcp"})


def iv_from_sinf2(sinf2_bytes: bytes) -> bytes:
    """Return the 16-byte plaintext IV of the last 04 10 block."""
    last = -1
    i = sinf2_bytes.find(_IV_TAG)
    while i >= 0:
        last = i
        i = sinf2_bytes.find(_IV_TAG, i + 1)
    if last < 0:
        raise ValueError("no 04 10 IV block found in sinf2")
    iv = sinf2_bytes[last + 2 : last + 18]
    if len(iv) != 16:
        raise ValueError("sinf2 IV block is shorter than 16 bytes")
    return iv


def derive_track_key_iv(sinf2_bytes: bytes, track: str = "audio"):
    """Return (key, iv, steps) for ``track`` in {"audio", "video", "text", "subtitle", "clcp"}."""
    iv = iv_from_sinf2(sinf2_bytes)
    if track == "audio":
        key, _iv, _rk, steps = audio.derive_audio_key_iv(sinf2_bytes)
        return key, iv, steps
    if track == "video":
        info = video.parse_sinf2_fields(sinf2_bytes)
        d98 = video.derive_d98({}, info, b"")
        k0, _e, _rk, _null = video.d98_to_k0(d98)
        return k0, iv, 0
    if track in _TEXT_ALIASES:
        key, _iv, _rk, steps = text.derive_text_key_iv(sinf2_bytes)
        return key, iv, steps
    raise ValueError("track must be 'audio', 'video', or 'text' ('subtitle'/'clcp')")
