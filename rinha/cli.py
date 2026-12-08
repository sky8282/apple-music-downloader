"""Command-line interface for Rinha."""

from __future__ import annotations

import argparse
import base64
import binascii
import json
import os
import sys

from . import aes
from .errors import RinhaError
from .extract import extract, prefetch_key_iv

__all__ = ["main"]

_SUBCOMMANDS = {"extract", "prefetch", "decrypt", "classic"}


def _add_identity_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "-d",
        "--device-id",
        default=None,
        help="device_infos[8] string of the source device (8..80 bytes)",
    )
    parser.add_argument(
        "--cert",
        default=None,
        help="FairPlay leaf certificate path (DER)",
    )
    parser.add_argument(
        "--cert-oid",
        default=None,
        help="20-byte hex FairPlay certificate OID payload (overrides --cert)",
    )
    parser.add_argument(
        "--key1",
        default=None,
        help="16-byte hex KEY1 (bypasses device-id / cert derivation)",
    )
    parser.add_argument(
        "--no-strict",
        action="store_true",
        help="skip TLV structure validation on unwrapped payload",
    )


_HEX_CHARS = frozenset("0123456789abcdefABCDEF")
_URLSAFE_TABLE = str.maketrans("-_", "+/")


def _read_ck_arg(arg: str):
    if arg == "-":
        return sys.stdin.buffer.read()
    return arg


def _try_decode_base64(compact: str) -> bytes | None:
    b64 = compact.translate(_URLSAFE_TABLE)
    if "=" not in b64:
        rem = len(b64) % 4
        if rem == 1:
            return None
        if rem:
            b64 += "=" * (4 - rem)
    try:
        return base64.b64decode(b64, validate=True)
    except (binascii.Error, ValueError):
        return None


def _try_decode_hex(compact: str) -> bytes | None:
    if len(compact) % 2 != 0 or not all(ch in _HEX_CHARS for ch in compact):
        return None
    try:
        return bytes.fromhex(compact)
    except ValueError:
        return None


def _decode_sinf2_text(text: str) -> bytes:
    s = text.strip()
    if not s:
        raise RinhaError(
            "empty sinf2 input (input is neither an existing file nor valid base64/hex)"
        )
    explicit_b64 = s[:7].lower() == "base64:"
    if explicit_b64:
        s = s[7:].strip()
    compact = "".join(s.split())
    if not compact:
        raise RinhaError(
            "empty sinf2 input (input is neither an existing file nor valid base64/hex)"
        )
    b64_raw = _try_decode_base64(compact)
    if explicit_b64:
        if b64_raw is not None:
            return b64_raw
        raise RinhaError(
            "sinf2 input is neither an existing file nor valid base64/hex "
            "(invalid base64 after 'base64:' prefix)"
        )
    hex_raw = _try_decode_hex(compact)
    if b64_raw is not None:
        if hex_raw is not None and b"\x04\x10" not in b64_raw and b"\x04\x10" in hex_raw:
            return hex_raw
        return b64_raw
    if hex_raw is not None:
        return hex_raw
    raise RinhaError(
        "sinf2 input is neither an existing file nor valid base64/hex"
    )


def _looks_like_plist(data: bytes) -> bool:
    """True when data looks like an XML or binary property list."""
    if data.startswith(b"bplist00"):
        return True
    head = data[:256].lstrip()
    return (
        head.startswith(b"<?xml")
        or head.startswith(b"<plist")
        or head.startswith(b"<!DOCTYPE plist")
    )


def _load_sinf2_arg(arg: str) -> tuple[bytes, bool]:
    """Load sinf2 bytes from stdin ('-'), a file path, base64/hex text, or a plist.

    A subPlaybackDispatch plist is returned verbatim so the caller can derive
    every track it lists.
    """
    raw_or_arg = _read_ck_arg(arg)
    if isinstance(raw_or_arg, bytes):
        if not raw_or_arg:
            raise RinhaError(
                "empty sinf2 input (input is neither an existing file nor valid base64/hex)"
            )
        if bytes(1) in raw_or_arg or _looks_like_plist(raw_or_arg):
            return raw_or_arg, False
        try:
            text = raw_or_arg.decode("utf-8")
        except UnicodeDecodeError:
            return raw_or_arg, False
        if _looks_like_plist(text.encode("utf-8")):
            return text.encode("utf-8"), False
        return _decode_sinf2_text(text), False

    try:
        is_file = os.path.isfile(raw_or_arg)
    except (OSError, ValueError):
        is_file = False

    if is_file:
        with open(raw_or_arg, "rb") as fh:
            data = fh.read()
        if _looks_like_plist(data):
            return data, True
        if data and bytes(1) not in data:
            try:
                decoded = _decode_sinf2_text(data.decode("utf-8"))
            except (UnicodeDecodeError, RinhaError):
                return data, True
            if bytes((4, 16)) in decoded:
                return decoded, True
        return data, True

    stripped = raw_or_arg.lstrip()
    if (
        stripped.startswith("<?xml")
        or stripped.startswith("<plist")
        or stripped.startswith("<!DOCTYPE plist")
    ):
        return raw_or_arg.encode("utf-8"), False

    return _decode_sinf2_text(raw_or_arg), False


def _cmd_extract(args: argparse.Namespace) -> int:
    res = extract(
        _read_ck_arg(args.content_key),
        device_id=args.device_id,
                cert_part2=args.cert_oid,
        cert_path=args.cert,
        key1=args.key1,
        strict=not args.no_strict,
    )
    if args.json:
        print(json.dumps(res.to_dict(), indent=2))
    else:
        print(f"kind    : {res.kind}")
        print(f"key     : {res.key_hex}")
        print(f"iv      : {res.iv_hex}")
        print(f"variant : {res.variant}")
        print(f"verified: {res.verified}")
        if res.skd_uri:
            print(f"skd_uri : {res.skd_uri}")
        if res.sel is not None:
            print(f"sel     : {res.sel}")
        if not res.verified:
            print(
                "warning : payload could not be unwrapped with this identity; "
                "returning the prefetch placeholder constants instead",
                file=sys.stderr,
            )
    return 0


def _cmd_prefetch(args: argparse.Namespace) -> int:
    res = prefetch_key_iv()
    if args.json:
        print(json.dumps(res.to_dict(), indent=2))
    else:
        print(f"kind    : {res.kind}")
        print(f"key     : {res.key_hex}")
        print(f"iv      : {res.iv_hex}")
        print(f"skd_uri : {res.skd_uri}")
    return 0


def _cmd_decrypt(args: argparse.Namespace) -> int:
    if args.prefetch:
        res = prefetch_key_iv()
    else:
        if not args.content_key:
            raise RinhaError("decrypt requires -k/--content-key or --prefetch")
        res = extract(
            _read_ck_arg(args.content_key),
            device_id=args.device_id,
                        cert_part2=args.cert_oid,
            cert_path=args.cert,
            key1=args.key1,
            strict=not args.no_strict,
        )

    with open(args.input, "rb") as fh:
        ct = fh.read()
    if len(ct) % 16 != 0:
        raise RinhaError(f"ciphertext length must be a multiple of 16 bytes, got {len(ct)}")
    pt = aes.cbc_decrypt(res.key, res.iv, ct)
    if args.output == "-":
        sys.stdout.buffer.write(pt)
    else:
        with open(args.output, "wb") as fh:
            fh.write(pt)
        print(
            f"decrypted {len(pt)} bytes -> {args.output} "
            f"(key={res.key_hex} iv={res.iv_hex})",
            file=sys.stderr,
        )
    return 0


def _print_dispatch(doc: dict) -> None:
    for song in doc["songs"]:
        print(f"songId  : {song.get('songId')}")
        for asset in song["assets"]:
            print(f"asset   : {asset.get('flavor')} ({asset.get('file_size')} bytes)")
            for entry in asset["tracks"]:
                if "error" in entry:
                    print(
                        f"  id {entry['id']}  {entry['track']:<8} ERROR: {entry['error']}"
                    )
                else:
                    print(
                        f"  id {entry['id']}  {entry['track']:<8} "
                        f"key={entry['key']}  iv={entry['iv']}"
                    )


def _cmd_classic_key(args: argparse.Namespace) -> int:
    """Derive AES-128 keys and IVs from a sinf2 blob or a dispatch plist.

    A single sinf2 blob yields one track. A subPlaybackDispatch plist yields
    every track of every asset it lists; --track narrows the selection.

    The IV comes from sinf2: the audio path uses the 04 10 OCTET STRING the
    audio VM is seeded with while the other paths use the last one. Both agree
    whenever sinf2 carries a single 04 10 pair.
    """
    from .classic.dispatch import (
        _derive_parsed_dispatch,
        derive_key_iv,
        looks_like_plist,
        parse_dispatch,
    )

    if args.jobs is not None and args.jobs < 1:
        raise RinhaError("--jobs must be >= 1")

    data, from_file = _load_sinf2_arg(args.sinf2)

    if looks_like_plist(data):
        parsed = parse_dispatch(data)
        progress_cb = None
        if args.progress:
            import time

            t0 = time.monotonic()

            def _on_progress(done: int, total: int, info: dict) -> None:
                dt = time.monotonic() - t0
                status = f"ERROR: {info['error']}" if "error" in info else "ok"
                print(
                    f"[{done}/{total}] {info.get('flavor')} "
                    f"id={info.get('id')} {info.get('track')} ({status}, {dt:.2f}s)",
                    file=sys.stderr,
                    flush=True,
                )

            progress_cb = _on_progress

        doc = _derive_parsed_dispatch(
            parsed,
            args.track,
            jobs=args.jobs,
            progress=progress_cb,
        )
        if args.json:
            print(json.dumps(doc, indent=2))
        else:
            _print_dispatch(doc)
        return 0

    track = args.track or "audio"
    try:
        key, iv, steps = derive_key_iv(data, track)
    except (ValueError, RuntimeError) as exc:
        if from_file:
            raise RinhaError(f"cannot derive the {track} track key: {exc}") from exc
        raise RinhaError(
            f"cannot derive the {track} track key: {exc} "
            "(sinf2 input is neither an existing file nor valid base64/hex of a complete DER)"
        ) from exc
    if args.json:
        print(json.dumps({
            "track": track,
            "key": key.hex(),
            "iv": iv.hex(),
            "vm_steps": steps,
        }, indent=2))
    else:
        print(f"track   : {track}")
        print(f"key     : {key.hex()}")
        print(f"iv      : {iv.hex()}")
    return 0


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rinha",
        description=(
            "Extract standard AES-128-CBC key and IV directly from an Apple "
            "Music contentKey and device identity."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_ext = sub.add_parser(
        "extract",
        help="extract AES-128 key and IV from a contentKey",
    )
    p_ext.add_argument(
        "content_key",
        help="contentKey file path, base64/hex string, JSON file, or '-' for stdin",
    )
    _add_identity_args(p_ext)
    p_ext.add_argument("--json", action="store_true", help="output JSON")
    p_ext.set_defaults(func=_cmd_extract)

    p_pre = sub.add_parser(
        "prefetch",
        help="print the default AES-128 key and IV for prefetchKey segments",
    )
    p_pre.add_argument("--json", action="store_true", help="output JSON")
    p_pre.set_defaults(func=_cmd_prefetch)

    p_dec = sub.add_parser(
        "decrypt",
        help="decrypt a 16-byte aligned sample using standard AES-128-CBC",
    )
    p_dec.add_argument("input", help="ciphertext file path")
    p_dec.add_argument("output", help="output file path (or '-' for stdout)")
    p_dec.add_argument(
        "-k",
        "--content-key",
        default=None,
        help="contentKey path/base64/hex (omit when using --prefetch)",
    )
    p_dec.add_argument(
        "--prefetch",
        action="store_true",
        help="use the default prefetchKey AES-128 key and IV",
    )
    _add_identity_args(p_dec)
    p_dec.set_defaults(func=_cmd_decrypt)

    p_cls = sub.add_parser(
        "classic",
        help="classic (sinf/sinf2) track keys",
    )
    cls_sub = p_cls.add_subparsers(dest="classic_command", required=True)
    p_cls_key = cls_sub.add_parser("key", help="derive a track key/IV from a sinf2 blob")
    p_cls_key.add_argument(
        "sinf2",
        help="sinf2.der file path, base64/hex string, '-' for stdin, "
        "or a subPlaybackDispatch plist",
    )
    p_cls_key.add_argument(
        "--track",
        choices=["audio", "video", "text", "subtitle", "clcp"],
        default=None,
        help="track to derive for a single sinf2 blob (default: audio); "
        "narrows the selection when the input is a dispatch plist",
    )
    p_cls_key.add_argument(
        "-j",
        "--jobs",
        type=int,
        default=None,
        help="worker processes for dispatch plists (default: min(cpu, tasks); 1 for serial)",
    )
    p_cls_key.add_argument(
        "--progress",
        action="store_true",
        help="print per-track progress to stderr for dispatch plists",
    )
    p_cls_key.add_argument("--json", action="store_true", help="output JSON")
    p_cls_key.set_defaults(func=_cmd_classic_key)

    return parser


def main(argv: list[str] | None = None) -> int:
    raw_argv = list(sys.argv[1:] if argv is None else argv)
    if raw_argv and raw_argv[0] not in _SUBCOMMANDS and not raw_argv[0].startswith("-"):
        raw_argv = ["extract", *raw_argv]

    parser = _build_parser()
    args = parser.parse_args(raw_argv)
    try:
        return int(args.func(args))
    except RinhaError as exc:
        print(f"rinha: error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
