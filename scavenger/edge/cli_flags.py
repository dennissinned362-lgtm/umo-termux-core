#!/usr/bin/env python3
"""Scavenger AR Edge — manual flag CLI for field logging (Termux)."""

from __future__ import annotations

import argparse
import json
import sys

from scoring import (
    SpecimenInput,
    ThermalReading,
    fuse,
    dig_priority,
    result_to_dict,
)
from field_log import log_decision, log_dig_pin, DEFAULT_LOG


def cmd_dig(args: argparse.Namespace) -> int:
    t = ThermalReading(
        cool_score=args.cool,
        ambient_ok=not args.no_ambient,
        sun_exposed=not args.shade,
        proximity_ok=not args.no_prox,
    )
    d = dig_priority(t)
    path = log_dig_pin(args.cool, args.lat, args.lon, path=args.log)
    print(json.dumps({
        "type": "dig_pin",
        "decision": d.value,
        "cool_score": args.cool,
        "log": path,
    }, indent=2))
    return 0


def cmd_score(args: argparse.Namespace) -> int:
    flags = []
    if args.flags:
        flags = [f.strip() for f in args.flags.split(",") if f.strip()]
    thermal = None
    if args.cool is not None:
        thermal = ThermalReading(
            cool_score=args.cool,
            ambient_ok=not args.no_ambient,
            sun_exposed=not args.shade,
            proximity_ok=not args.no_prox,
        )
    specimen = SpecimenInput(
        specimen_id=args.id,
        thermal=thermal,
        morph_flags=flags,
        electro_conductive=args.electro if args.electro is not None else None,
        size_mm=args.size,
        notes=args.notes or "",
    )
    result = fuse(specimen)
    data = result_to_dict(result)
    gps = {}
    if args.lat is not None and args.lon is not None:
        gps = {"lat": args.lat, "lon": args.lon}
    path = log_decision(data, gps=gps or None, path=args.log)
    data["log"] = path
    print(json.dumps(data, indent=2))
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Scavenger AR Edge field CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add_common(sp: argparse.ArgumentParser) -> None:
        sp.add_argument("--log", default=DEFAULT_LOG, help="JSONL log path")
        sp.add_argument("--shade", action="store_true")
        sp.add_argument("--no-ambient", action="store_true")
        sp.add_argument("--no-prox", action="store_true")
        sp.add_argument("--lat", type=float, default=None)
        sp.add_argument("--lon", type=float, default=None)

    d = sub.add_parser("dig", help="Log dig-priority pin from cool score")
    add_common(d)
    d.add_argument("--cool", type=float, required=True)
    d.set_defaults(func=cmd_dig)

    s = sub.add_parser("score", help="Score specimen with manual morph flags")
    add_common(s)
    s.add_argument("--id", required=True)
    s.add_argument("--cool", type=float, default=None)
    s.add_argument("--flags", default="", help="Comma-separated MorphFlag names")
    s.add_argument("--size", type=float, default=None)
    s.add_argument("--electro", type=lambda x: x.lower() == "true", default=None)
    s.add_argument("--notes", default="")
    s.set_defaults(func=cmd_score)

    args = p.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
