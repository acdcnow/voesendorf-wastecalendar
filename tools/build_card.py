#!/usr/bin/env python3
"""Build dist/voesendorf-waste-card.js from src/ + data/.

The card is shipped as ONE self-contained JavaScript file: the calendar data and
the street geometry (for deriving the collection area from the Home Assistant
home coordinates) are inlined, so it works without an integration, without a map
and without a single network request.

Usage:  python tools/build_card.py [--year 2027] [--version 1.0.0]
"""

from __future__ import annotations

import argparse
import json
import pathlib

COORD_DIGITS = 5  # ~1 m precision, keeps the bundled geometry small


def streets_payload(path: pathlib.Path) -> dict:
    """Zone-tagged street lines and settlement areas from data/streets.geojson."""
    geo = json.loads(path.read_text(encoding="utf-8"))
    zones: dict[str, dict[str, list]] = {}
    for feature in geo["features"]:
        properties = feature["properties"]
        zone = properties.get("zone")
        geometry = feature["geometry"]
        if not zone or not geometry:
            continue
        if properties.get("kind") == "street" and geometry["type"] == "LineString":
            entry = zones.setdefault(zone, {"lines": [], "areas": []})
            entry["lines"].append([
                [round(lon, COORD_DIGITS), round(lat, COORD_DIGITS)]
                for lon, lat in geometry["coordinates"]
            ])
        elif properties.get("kind") == "settlement" and geometry["type"] == "Polygon":
            entry = zones.setdefault(zone, {"lines": [], "areas": []})
            outer_ring = geometry["coordinates"][0]
            entry["areas"].append([
                [round(lon, COORD_DIGITS), round(lat, COORD_DIGITS)]
                for lon, lat in outer_ring
            ])
    return zones


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--year", type=int, default=2027)
    ap.add_argument("--version", default="1.0.0")
    ap.add_argument("--source", type=pathlib.Path,
                    default=pathlib.Path("src/voesendorf-waste-card.js"))
    ap.add_argument("--data", type=pathlib.Path, default=None)
    ap.add_argument("--streets", type=pathlib.Path,
                    default=pathlib.Path("data/streets.geojson"))
    ap.add_argument("--out", type=pathlib.Path,
                    default=pathlib.Path("dist/voesendorf-waste-card.js"))
    args = ap.parse_args()

    data_path = args.data or pathlib.Path(f"data/voesendorf_waste_{args.year}.json")
    schedule = json.loads(data_path.read_text(encoding="utf-8"))

    # compact but still readable JSON, no pretty printing to keep the file small
    schedule_json = json.dumps(schedule, ensure_ascii=False, separators=(",", ":"))
    streets_json = json.dumps(streets_payload(args.streets), ensure_ascii=False,
                              separators=(",", ":"))

    source = args.source.read_text(encoding="utf-8")
    for placeholder, payload in (("__SCHEDULE_DATA__", schedule_json),
                                 ("__STREETS_DATA__", streets_json),
                                 ("__VERSION__", args.version)):
        if placeholder not in source:
            raise SystemExit(f"placeholder {placeholder} missing in {args.source}")
        source = source.replace(placeholder, payload)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(source, encoding="utf-8")
    print(f"wrote {args.out}  ({args.out.stat().st_size / 1024:.0f} kB, card v{args.version})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
