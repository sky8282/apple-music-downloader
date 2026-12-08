"""Classic (sinf/sinf2) track key derivation.

The modules here turn a track's sinf2.der into the AES-128-CBC key and IV
used for that track. They load lazily: the audio path pulls in a 2.4 MB
instruction IR plus an 833 KB data image, and the text path pulls in its
generated VM #3 tables, so ``import rinha.classic`` stays cheap.
"""

from __future__ import annotations

__all__ = [
    "derive_audio_key_iv",
    "derive_text_key_iv",
    "derive_rk88",
    "parse_sinf2",
    "derive_track_key_iv",
    "iv_from_sinf2",
    "decode_rk88_text",
    "derive_dispatch",
    "parse_dispatch",
    "M_INV_KR6_TEXT",
]

_AUDIO = frozenset({"derive_audio_key_iv", "derive_rk88", "parse_sinf2"})
_TEXT = frozenset({"derive_text_key_iv"})
_TRACKS = frozenset({"derive_track_key_iv", "iv_from_sinf2"})
_DECODE = frozenset({"decode_rk88_text", "M_INV_KR6_TEXT"})
_DISPATCH = frozenset({"derive_dispatch", "parse_dispatch"})


def __getattr__(name: str):
    if name in _AUDIO:
        from . import audio

        return getattr(audio, name)
    if name in _TEXT:
        from . import text

        return getattr(text, name)
    if name in _TRACKS:
        from . import tracks

        return getattr(tracks, name)
    if name in _DISPATCH:
        from . import dispatch

        return getattr(dispatch, name)
    if name in _DECODE:
        from . import decode

        return getattr(decode, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
