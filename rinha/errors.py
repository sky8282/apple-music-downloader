"""Rinha exception hierarchy."""

from __future__ import annotations

__all__ = [
    "RinhaError",
    "ContentKeyError",
    "IdentityError",
    "UnwrapError",
]


class RinhaError(Exception):
    """Base error for all Rinha operations."""


class ContentKeyError(RinhaError):
    """Raised when a content key blob cannot be parsed or validated."""


class IdentityError(RinhaError):
    """Raised when device identity parameters are invalid."""


class UnwrapError(RinhaError):
    """Raised when unwrapping a content key fails TLV validation."""
