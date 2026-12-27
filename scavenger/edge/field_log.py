"""
Scavenger AR Edge — offline JSONL field log (Termux safe).
Sync to Drive later; no network required on site.
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from typing import Any, Dict, Optional

DEFAULT_LOG = os.path.expanduser("~/scavenger_field_log.jsonl")


def append_log(entry: Dict[str, Any], path: str = DEFAULT_LOG) -> str:
    entry = dict(entry)
    entry.setdefault("logged_at", datetime.now(timezone.utc).isoformat())
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return path


def log_decision(
    fusion: Dict[str, Any],
    gps: Optional[Dict[str, float]] = None,
    path: str = DEFAULT_LOG,
) -> str:
    entry = {
        "type": "specimen_decision",
        "fusion": fusion,
        "gps": gps or {},
    }
    return append_log(entry, path)


def log_dig_pin(
    cool_score: float,
    lat: Optional[float] = None,
    lon: Optional[float] = None,
    path: str = DEFAULT_LOG,
) -> str:
    return append_log(
        {
            "type": "dig_pin",
            "cool_score": cool_score,
            "gps": {"lat": lat, "lon": lon},
        },
        path,
    )
