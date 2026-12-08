"""Rinha: direct AES-128-CBC Key & IV extractor from contentKey and device identity."""

from __future__ import annotations

from .constants import (
    DEFAULT_CERT_OID_PART2,
    PREFETCH_IV,
    PREFETCH_KEY,
    PREFETCH_KEY_URI,
)
from .contentkey import ContentKey
from .errors import ContentKeyError, IdentityError, RinhaError, UnwrapError
from .extract import KeyResult, extract, prefetch_key_iv
from .unwrap import DeviceIdentity, UnwrappedContentKey, derive_key1, extract_cert_oid, unwrap_content_key

__version__ = "1.5.0"

__all__ = [
    "__version__",
    "PREFETCH_KEY",
    "PREFETCH_IV",
    "PREFETCH_KEY_URI",
    "DEFAULT_CERT_OID_PART2",
    "RinhaError",
    "ContentKeyError",
    "IdentityError",
    "UnwrapError",
    "ContentKey",
    "DeviceIdentity",
    "UnwrappedContentKey",
    "KeyResult",
    "extract_cert_oid",
    "derive_key1",
    "unwrap_content_key",
    "prefetch_key_iv",
    "extract",
]
