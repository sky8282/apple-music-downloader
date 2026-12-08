"""Apple Music contentKey (persistentKey) container parser.

Supports both standard content keys (452 B, header 00 05 01 c0) and
prefetch keys (468 B, header 00 05 01 d0), from raw bytes, base64, hex,
JSON wrappers, or file paths.
"""

from __future__ import annotations

import base64
import binascii
import json
import os
from dataclasses import dataclass

from .errors import ContentKeyError

__all__ = [
    "MAGIC",
    "HEADER_LEN",
    "CONTENT_BODY_LEN",
    "CONTENT_TOTAL_LEN",
    "PREFETCH_BODY_LEN",
    "PREFETCH_TOTAL_LEN",
    "ContentKey",
]

MAGIC = b"\x00\x05"
HEADER_LEN = 4
CONTENT_BODY_LEN = 448
CONTENT_TOTAL_LEN = HEADER_LEN + CONTENT_BODY_LEN  # 452
PREFETCH_BODY_LEN = 464
PREFETCH_TOTAL_LEN = HEADER_LEN + PREFETCH_BODY_LEN  # 468


@dataclass(frozen=True)
class ContentKey:
    """Validated 452-byte content key or 468-byte prefetch key."""

    raw: bytes

    def __post_init__(self) -> None:
        raw = bytes(self.raw)
        if len(raw) not in (CONTENT_TOTAL_LEN, PREFETCH_TOTAL_LEN):
            raise ContentKeyError(
                f"contentKey must be {CONTENT_TOTAL_LEN} (content) or "
                f"{PREFETCH_TOTAL_LEN} (prefetch) bytes, got {len(raw)}"
            )
        if raw[:2] != MAGIC:
            raise ContentKeyError(
                f"unexpected contentKey magic {raw[:2].hex()} (want {MAGIC.hex()})"
            )
        declared = int.from_bytes(raw[2:4], "big")
        expected = len(raw) - HEADER_LEN
        if declared != expected:
            raise ContentKeyError(
                f"contentKey declares {declared}-byte body, actual length is {expected}"
            )
        object.__setattr__(self, "raw", raw)

    @property
    def body(self) -> bytes:
        return self.raw[HEADER_LEN:]

    @property
    def variant(self) -> str:
        """Container variant: "compact" (452 B) or "extended" (468 B).

        The extended variant is the one the prefetch placeholder uses, but it
        is also issued for ordinary per-track keys, so it must never be used
        on its own to classify a content key.
        """
        return "extended" if len(self.raw) == PREFETCH_TOTAL_LEN else "compact"

    @property
    def is_prefetch(self) -> bool:
        """Deprecated: mirrors the container variant, not the key identity."""
        return len(self.raw) == PREFETCH_TOTAL_LEN

    @property
    def kind(self) -> str:
        return "prefetch" if self.is_prefetch else "content"

    @classmethod
    def from_bytes(cls, data: bytes) -> "ContentKey":
        return cls(bytes(data))

    @classmethod
    def from_text(cls, text: str) -> "ContentKey":
        s = text.strip()
        if not s:
            raise ContentKeyError("empty contentKey input")
        if s.startswith("{"):
            try:
                obj = json.loads(s)
            except json.JSONDecodeError as exc:
                raise ContentKeyError(f"invalid JSON contentKey wrapper: {exc}") from exc
            extracted = _extract_from_json(obj)
            if extracted is None:
                raise ContentKeyError("JSON object does not contain a contentKey field")
            return cls.from_text(extracted)
        compact = "".join(s.split())
        if len(compact) in (CONTENT_TOTAL_LEN * 2, PREFETCH_TOTAL_LEN * 2):
            try:
                raw = bytes.fromhex(compact)
                if raw[:2] == MAGIC:
                    return cls(raw)
            except ValueError:
                pass
        try:
            raw = base64.b64decode(compact, validate=True)
        except binascii.Error as exc:
            raise ContentKeyError(f"contentKey is neither valid base64 nor hex: {exc}") from exc
        return cls(raw)

    @classmethod
    def from_file(cls, path: str | os.PathLike[str]) -> "ContentKey":
        with open(path, "rb") as fh:
            data = fh.read()
        return cls.parse_bytes_or_text(data)

    @classmethod
    def parse_bytes_or_text(cls, data: bytes) -> "ContentKey":
        if len(data) in (CONTENT_TOTAL_LEN, PREFETCH_TOTAL_LEN) and data[:2] == MAGIC:
            return cls(data)
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ContentKeyError(
                f"unrecognized binary contentKey ({len(data)} bytes, head={data[:4].hex()})"
            ) from exc
        return cls.from_text(text)

    @classmethod
    def parse(cls, source) -> "ContentKey":
        """Accept a ContentKey, file path, raw bytes, base64, hex, or JSON string."""
        if isinstance(source, cls):
            return source
        if isinstance(source, (bytes, bytearray, memoryview)):
            return cls.parse_bytes_or_text(bytes(source))
        if isinstance(source, os.PathLike):
            return cls.from_file(source)
        if isinstance(source, str):
            if len(source) < 512 and os.path.isfile(source):
                return cls.from_file(source)
            return cls.from_text(source)
        raise ContentKeyError(f"unsupported contentKey source type: {type(source).__name__}")


def _extract_from_json(obj) -> str | None:
    if not isinstance(obj, dict):
        return None
    for key in ("contentKey", "persistentKey", "key", "ckc", "payload"):
        val = obj.get(key)
        if isinstance(val, str) and val.strip():
            return val
    for container in ("data", "result", "response"):
        sub = obj.get(container)
        if isinstance(sub, dict):
            found = _extract_from_json(sub)
            if found is not None:
                return found
    return None
