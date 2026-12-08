"""subPlaybackDispatch plist support: every track's key and IV in one pass.

A dispatch plist (XML or binary) lists ``songList[].assets[].sinfs[]``. Each
sinf entry carries an ``id`` (1 = video, 2 = audio, 3 = text/subtitle) and the
``sinf2`` box for that track, so one document yields every track key at once.

Nothing here decrypts media: the keys come from the same per-track derivations
as ``rinha.classic.tracks``.
"""
from __future__ import annotations

import os
import plistlib
from typing import Callable

from ..errors import RinhaError

__all__ = [
    "TRACK_NAMES",
    "derive_dispatch",
    "derive_key_iv",
    "looks_like_dispatch",
    "looks_like_plist",
    "parse_dispatch",
]

TRACK_NAMES = {1: "video", 2: "audio", 3: "text"}

_TRACK_ALIASES = {
    "video": "video",
    "audio": "audio",
    "text": "text",
    "subtitle": "text",
    "clcp": "text",
}
_DERIVABLE = frozenset({"video", "audio", "text"})
_HEAVY_TRACKS = frozenset({"audio", "text"})
_HEAVY_ORDER = {"audio": 0, "text": 1}
_IV_TAG = b"\x04\x10"


def _iv_from_sinf2(sinf2_bytes: bytes) -> bytes:
    """Return the 16-byte plaintext IV of the last 04 10 block."""
    last = sinf2_bytes.rfind(_IV_TAG)
    if last < 0:
        raise ValueError("no 04 10 IV block found in sinf2")
    iv = sinf2_bytes[last + 2 : last + 18]
    if len(iv) != 16:
        raise ValueError("sinf2 IV block is shorter than 16 bytes")
    return iv


def looks_like_plist(data: bytes) -> bool:
    """True when ``data`` looks like an XML or binary property list."""
    if data.startswith(b"bplist00"):
        return True
    head = data[:256].lstrip()
    return (
        head.startswith(b"<?xml")
        or head.startswith(b"<plist")
        or head.startswith(b"<!DOCTYPE plist")
    )


def looks_like_dispatch(data: bytes) -> bool:
    """True when ``data`` is a plist carrying a ``songList``."""
    if not looks_like_plist(data):
        return False
    try:
        obj = plistlib.loads(data)
    except Exception:
        return False
    return isinstance(obj, dict) and obj.get("songList") is not None


def derive_key_iv(sinf2_bytes: bytes, track: str = "audio"):
    """Return ``(key, iv, steps)`` for one track's sinf2 blob.

    Imports only the track-specific derivation module so worker processes and
    single-track callers avoid loading unrelated VM tables.
    """
    norm = _TRACK_ALIASES.get(track)
    if norm == "audio":
        from . import audio as _audio

        key, iv, _rk, steps = _audio.derive_audio_key_iv(sinf2_bytes)
        return key, iv, steps
    if norm == "text":
        from . import text as _text

        key, iv, _rk, steps = _text.derive_text_key_iv(sinf2_bytes)
        return key, iv, steps
    if norm == "video":
        from . import video as _video

        iv = _iv_from_sinf2(sinf2_bytes)
        info = _video.parse_sinf2_fields(sinf2_bytes)
        d98 = _video.derive_d98({}, info, b"")
        k0, _e, _rk, _null = _video.d98_to_k0(d98)
        return k0, iv, 0
    raise ValueError("track must be 'audio', 'video', or 'text' ('subtitle'/'clcp')")


def parse_dispatch(data: bytes) -> dict:
    """Parse a dispatch plist into ``{"songs": [{"songId", "assets": [...]}]}``."""
    if not looks_like_plist(data):
        raise RinhaError("input is not a subPlaybackDispatch plist")
    try:
        obj = plistlib.loads(data)
    except Exception as exc:
        raise RinhaError(f"cannot parse subPlaybackDispatch plist: {exc}") from exc
    if not isinstance(obj, dict) or obj.get("songList") is None:
        raise RinhaError("subPlaybackDispatch plist has no songList")
    songs_raw = obj["songList"]
    if isinstance(songs_raw, dict):
        songs_raw = [songs_raw]
    songs = []
    for song in songs_raw:
        if not isinstance(song, dict):
            continue
        songs.append(
            {"songId": song.get("songId"), "assets": _parse_assets(song.get("assets"))}
        )
    return {"songs": songs}


def _parse_assets(raw) -> list:
    assets = []
    for asset in raw or []:
        if not isinstance(asset, dict):
            continue
        sinfs = []
        for entry in asset.get("sinfs") or []:
            if not isinstance(entry, dict):
                continue
            sinfs.append(_parse_sinf(entry))
        assets.append(
            {
                "flavor": asset.get("flavor"),
                "file_size": asset.get("file-size"),
                "sinfs": sinfs,
            }
        )
    return assets


def _parse_sinf(entry: dict) -> dict:
    raw_id = entry.get("id")
    if isinstance(raw_id, (bytes, bytearray)):
        raw_id = raw_id.decode("ascii", "replace")
    try:
        track_id = int(raw_id)
    except (TypeError, ValueError):
        track_id = raw_id
    return {
        "id": track_id,
        "track": TRACK_NAMES.get(track_id, f"unknown-{track_id}"),
        "sinf2": entry.get("sinf2"),
    }


def _derive_worker(track: str, blob: bytes) -> tuple:
    """Worker entrypoint: derive one (track, sinf2) pair with lazy import."""
    try:
        key, iv, steps = derive_key_iv(blob, track)
    except Exception as exc:
        return (False, str(exc))
    return (True, key.hex(), iv.hex(), steps)


def _make_record(entry_id, track_name: str, outcome: tuple) -> dict:
    record = {"id": entry_id, "track": track_name}
    if outcome[0]:
        record["key"] = outcome[1]
        record["iv"] = outcome[2]
        record["vm_steps"] = outcome[3]
    else:
        record["error"] = outcome[1]
    return record


def _mp_context():
    import multiprocessing
    import threading

    if os.name == "posix" and threading.active_count() == 1:
        if "fork" in multiprocessing.get_all_start_methods():
            return multiprocessing.get_context("fork")
    return multiprocessing.get_context()


def _derive_parsed_dispatch(
    doc: dict,
    track: str | None = None,
    jobs: int | None = None,
    progress: Callable[[int, int, dict], None] | None = None,
) -> dict:
    """Derive tracks for an already-parsed dispatch structure."""
    if jobs is not None and jobs < 1:
        raise ValueError("jobs must be >= 1")

    want = _TRACK_ALIASES.get(track, track) if track else None
    fast_groups: dict[tuple[str, bytes], list[tuple]] = {}
    heavy_groups: dict[tuple[str, bytes], list[tuple]] = {}
    immediate_done: list[tuple] = []
    total = 0

    for song in doc["songs"]:
        for asset in song["assets"]:
            flavor = asset.get("flavor")
            tracks: list = []
            for entry in asset.pop("sinfs"):
                if want is not None and entry["track"] != want:
                    continue
                total += 1
                idx = len(tracks)
                tracks.append(None)

                entry_id = entry["id"]
                track_name = entry["track"]
                blob = entry["sinf2"]
                if not isinstance(blob, (bytes, bytearray)) or not blob:
                    rec = {"id": entry_id, "track": track_name, "error": "missing sinf2"}
                    tracks[idx] = rec
                    immediate_done.append((flavor, rec))
                    continue
                if track_name not in _DERIVABLE:
                    rec = {
                        "id": entry_id,
                        "track": track_name,
                        "error": f"unsupported track id {entry_id}",
                    }
                    tracks[idx] = rec
                    immediate_done.append((flavor, rec))
                    continue

                key = (track_name, bytes(blob))
                slot = (tracks, idx, entry_id, track_name, flavor)
                if track_name in _HEAVY_TRACKS:
                    heavy_groups.setdefault(key, []).append(slot)
                else:
                    fast_groups.setdefault(key, []).append(slot)
            asset["tracks"] = tracks

    done = 0

    def _emit(flavor, rec: dict) -> None:
        nonlocal done
        done += 1
        if progress is not None:
            progress(done, total, {"flavor": flavor, **rec})

    for flavor, rec in immediate_done:
        _emit(flavor, rec)

    heavy_items = sorted(
        heavy_groups.items(),
        key=lambda item: _HEAVY_ORDER.get(item[0][0], 99),
    )
    unique_heavy = len(heavy_items)

    if jobs == 1 or unique_heavy <= 1:
        worker_count = 1
    else:
        cpu = os.cpu_count() or 1
        worker_count = min(cpu if jobs is None else jobs, unique_heavy)

    def _fill_slots(slots: list[tuple], outcome: tuple) -> None:
        for tracks_list, idx, entry_id, tname, flavor in slots:
            rec = _make_record(entry_id, tname, outcome)
            tracks_list[idx] = rec
            _emit(flavor, rec)

    if worker_count > 1:
        from concurrent.futures import ProcessPoolExecutor, as_completed

        try:
            ctx = _mp_context()
            with ProcessPoolExecutor(max_workers=worker_count, mp_context=ctx) as pool:
                future_map = {
                    pool.submit(_derive_worker, tname, blob): slots
                    for (tname, blob), slots in heavy_items
                }
                # Overlap lightweight tracks (video) with worker startup/execution.
                for (tname, blob), slots in fast_groups.items():
                    _fill_slots(slots, _derive_worker(tname, blob))
                fast_groups.clear()

                for fut in as_completed(future_map):
                    slots = future_map[fut]
                    try:
                        outcome = fut.result()
                    except Exception as exc:
                        outcome = (False, str(exc))
                    _fill_slots(slots, outcome)
            return doc
        except (OSError, PermissionError):
            worker_count = 1

    # Serial path (jobs=1, <=1 heavy track, or process pool unavailable).
    for (tname, blob), slots in fast_groups.items():
        _fill_slots(slots, _derive_worker(tname, blob))
    for (tname, blob), slots in heavy_items:
        _fill_slots(slots, _derive_worker(tname, blob))
    return doc


def derive_dispatch(
    data: bytes,
    track: str | None = None,
    jobs: int | None = None,
    progress: Callable[[int, int, dict], None] | None = None,
) -> dict:
    """Derive every track in a dispatch plist; ``track`` filters by name."""
    doc = parse_dispatch(data)
    return _derive_parsed_dispatch(doc, track=track, jobs=jobs, progress=progress)


def _derive_one(entry: dict) -> dict:
    record = {"id": entry["id"], "track": entry["track"]}
    blob = entry["sinf2"]
    if not isinstance(blob, (bytes, bytearray)) or not blob:
        record["error"] = "missing sinf2"
        return record
    if entry["track"] not in _DERIVABLE:
        record["error"] = f"unsupported track id {entry['id']}"
        return record
    return _make_record(entry["id"], entry["track"], _derive_worker(entry["track"], bytes(blob)))
