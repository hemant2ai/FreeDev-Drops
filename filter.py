"""CLI tool to search and filter FreeDev-Drops perks."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

DEFAULT_CSV = Path(__file__).resolve().parent / "drops.csv"


def load_drops(csv_path: Path = DEFAULT_CSV) -> list[dict[str, str]]:
    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        return [dict(r) for r in csv.DictReader(fh)]


def filter_drops(
    rows: list[dict[str, str]],
    *,
    keyword: str | None = None,
    category: str | None = None,
    eligibility: str | None = None,
    region: str | None = None,
    no_card: bool = False,
    include_expired: bool = False,
) -> list[dict[str, str]]:
    out = rows if include_expired else [r for r in rows if r.get("Status") != "Expired"]
    if no_card:
        out = [r for r in out if r.get("Card Required", "No").strip().lower() != "yes"]
    if category:
        cat = category.strip().lower()
        out = [r for r in out if cat in r.get("Category", "").lower()]
    if eligibility:
        elig = eligibility.strip().lower()
        out = [r for r in out if elig in r.get("Eligibility", "").lower()]
    if region:
        reg = region.strip().lower()
        out = [r for r in out if reg in r.get("Region", "").lower()]
    if keyword:
        q = keyword.strip().lower()
        out = [r for r in out if any(q in str(v).lower() for v in r.values())]
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Search & filter FreeDev-Drops perks.")
    parser.add_argument("-k", "--keyword", help="Search keyword across all fields")
    parser.add_argument("-c", "--category", help="Filter by category (e.g. AI & LLMs, Cloud, Student Perks)")
    parser.add_argument("-e", "--eligibility", help="Filter by eligibility (e.g. Students, Startups, Open Source, Everyone)")
    parser.add_argument("-r", "--region", help="Filter by region")
    parser.add_argument("--no-card", action="store_true", help="Exclude offers requiring a credit card")
    parser.add_argument("--include-expired", action="store_true")
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args(argv)

    results = filter_drops(
        load_drops(),
        keyword=args.keyword,
        category=args.category,
        eligibility=args.eligibility,
        region=args.region,
        no_card=args.no_card,
        include_expired=args.include_expired,
    )
    if args.json_output:
        print(json.dumps(results, indent=2))
        return 0

    print(f"\nFound {len(results)} free developer drop(s):\n")
    for idx, r in enumerate(results, start=1):
        print(f"{idx:>2}. {r['Title']} ({r['Provider']}) — {r['Estimated Value']} [{r['Eligibility']} | {r['Status']}]")
        print(f"    Claim: {r['Official URL']}")
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
