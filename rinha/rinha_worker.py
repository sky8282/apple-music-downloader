#!/usr/bin/env python3
"""
常驻 Rinha 离线密钥派生 Worker（stdin/stdout 单行 JSON 协议）。
与音乐服 apple_music_api.py 保持完全一致的调用链：
  DeviceIdentity.load(device_id=did) -> derive_key1 -> rinha.extract.extract(raw_ck, key1=key1)
"""

from __future__ import annotations

import base64
import json
import os
import sys
import time
import traceback
from typing import Any

_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_RINHA_DIR = os.environ.get("RINHA_DIR", "").strip()
for _p in (_RINHA_DIR, _BASE_DIR, os.path.dirname(_BASE_DIR)):
    if _p and os.path.isdir(_p) and _p not in sys.path:
        sys.path.insert(0, _p)

from rinha.constants import PREFETCH_IV, PREFETCH_KEY
from rinha.extract import extract as rinha_extract
from rinha.kernel import _load_tables
from rinha.unwrap import DeviceIdentity, derive_key1

FIXED_KEY_URI = "skd://itunes.apple.com/P000000000/s1/e1"
_KEY1_CACHE: dict[str, bytes] = {}


def _log(msg: str) -> None:
    #sys.stderr.write(f"[rinha-worker] {msg}\n")
    #sys.stderr.flush()
    pass


def _get_or_derive_key1(device_id: str) -> bytes:
    did = str(device_id or "").strip()
    if not did:
        raise RuntimeError("缺少 device_id，无法派生 Rinha KEY1")
    cached = _KEY1_CACHE.get(did)
    if cached is not None:
        return cached
    if hasattr(DeviceIdentity, "load"):
        identity = DeviceIdentity.load(device_id=did)
    else:
        identity = DeviceIdentity(device_id=did)
    key1 = derive_key1(identity)
    _KEY1_CACHE[did] = key1
    return key1


def _decode_content_key(content_key: Any) -> bytes:
    if isinstance(content_key, (bytes, bytearray, memoryview)):
        return bytes(content_key)
    s = str(content_key).strip()
    if not s:
        raise ValueError("缺少 content_key")
    # 音乐服与 wrapper 均为 Base64，兼容纯 Hex
    s_no_prefix = s[2:] if s.lower().startswith("0x") else s
    if len(s_no_prefix) in (904, 936) and all(c in "0123456789abcdefABCDEF" for c in s_no_prefix):
        return bytes.fromhex(s_no_prefix)
    return base64.b64decode(s)


def _extract_with_rinha(content_key: Any, device_id: str) -> tuple[bytes, bytes]:
    key1 = _get_or_derive_key1(device_id)
    raw_ck = _decode_content_key(content_key)
    res = rinha_extract(raw_ck, key1=key1)
    if hasattr(res, "key") and hasattr(res, "iv"):
        return bytes(res.key), bytes(res.iv)
    if isinstance(res, dict):
        return bytes(res["key"]), bytes(res["iv"])
    return bytes(res[0]), bytes(res[1])


def handle_request(req: dict[str, Any]) -> dict[str, Any]:
    req_id = req.get("id")
    if req.get("op", "extract") == "ping":
        return {"id": req_id, "ok": True, "pong": True}

    skd_uri = str(req.get("skd_uri") or req.get("uri") or "").strip()
    content_key = req.get("content_key")
    if content_key is None:
        content_key = req.get("contentKey")
    device_id = str(req.get("device_id") or req.get("deviceId") or "").strip()

    if skd_uri == FIXED_KEY_URI and not content_key:
        return {
            "id": req_id,
            "ok": True,
            "mode": "cbcs",
            "key": bytes(PREFETCH_KEY).hex(),
            "iv": bytes(PREFETCH_IV).hex(),
            "skd_uri": FIXED_KEY_URI,
            "selector": 0,
            "is_prefetch": True,
        }

    if not content_key:
        raise ValueError("缺少 content_key")

    key_bytes, iv_bytes = _extract_with_rinha(content_key, device_id)
    if len(key_bytes) != 16:
        raise RuntimeError(f"派生的 AES Key 长度异常: {len(key_bytes)} bytes")

    return {
        "id": req_id,
        "ok": True,
        "mode": "cbcs",
        "key": key_bytes.hex(),
        "iv": iv_bytes.hex(),
        "skd_uri": skd_uri,
        "selector": 0,
        "is_prefetch": False,
    }


def self_test() -> int:
    t0 = time.perf_counter()
    _load_tables()
    dt_ms = (time.perf_counter() - t0) * 1000.0
    print(
        json.dumps(
            {
                "ok": True,
                "tables_load_ms": round(dt_ms, 2),
                "prefetch_key": bytes(PREFETCH_KEY).hex(),
                "prefetch_iv": bytes(PREFETCH_IV).hex(),
            },
            ensure_ascii=False,
        )
    )
    return 0


def main() -> int:
    if "--self-test" in sys.argv:
        return self_test()

    t0 = time.perf_counter()
    _load_tables()
    _log(f"ready in {(time.perf_counter() - t0) * 1000:.1f}ms")

    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        req_id = None
        try:
            req = json.loads(line)
            if not isinstance(req, dict):
                raise ValueError("请求必须为 JSON 对象")
            req_id = req.get("id")
            resp = handle_request(req)
        except Exception as exc:
            _log(f"error id={req_id}: {exc}\n{traceback.format_exc().rstrip()}")
            resp = {"id": req_id, "ok": False, "error": str(exc)}

        sys.stdout.write(json.dumps(resp, ensure_ascii=False, separators=(",", ":")) + "\n")
        sys.stdout.flush()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())