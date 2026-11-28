"""Analytics summary for FreeDev-Drops."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent / "drops.csv"


def compute_stats(csv_path: Path = CSV_PATH) -> dict[str, object]:
    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        rows = [dict(r) for r in csv.DictReader(fh)]
    return {
        "total": len(rows),
        "by_category": dict(Counter(r["Category"] for r in rows).most_common()),
        "by_eligibility": dict(Counter(r["Eligibility"] for r in rows).most_common()),
        "by_status": dict(Counter(r["Status"] for r in rows).most_common()),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Show FreeDev-Drops statistics.")
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args(argv)

    summary = compute_stats()
    if args.json_output:
        print(json.dumps(summary, indent=2))
        return 0

    print(f"\n=== FreeDev-Drops Stats ({summary['total']} perks) ===\n")
    for label, key in (("Categories", "by_category"), ("Eligibility", "by_eligibility"), ("Status", "by_status")):
        print(f"{label}:")
        for k, v in summary[key].items():  # type: ignore[union-attr]
            print(f"  {k:<26} {v}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
