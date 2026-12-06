"""Validate drops.csv, compute statuses, sync OSS radar, export JSON & RSS, and update README.md."""

from __future__ import annotations

import argparse
import csv
import html
import json
import re
import urllib.error
import urllib.request
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path

from sync_drops import sync_oss_radar, write_oss_radar

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "drops.csv"
JSON_PATH = ROOT / "data" / "drops.json"
OSS_JSON_PATH = ROOT / "data" / "oss_radar.json"
FEED_PATH = ROOT / "feed.xml"
README_PATH = ROOT / "README.md"

FIELDNAMES = [
    "Title",
    "Provider",
    "Category",
    "Estimated Value",
    "Eligibility",
    "Card Required",
    "Region",
    "Expiry",
    "Status",
    "Last Verified",
    "Official URL",
    "Tags",
    "Notes",
]

STATS_START = "<!-- DROPS_STATS:START -->"
STATS_END = "<!-- DROPS_STATS:END -->"
TABLE_START = "<!-- DROPS_TABLE:START -->"
TABLE_END = "<!-- DROPS_TABLE:END -->"


def compute_status(expiry: str, today: date | None = None) -> str:
    val = (expiry or "").strip()
    lower = val.lower()
    if lower in {"", "ongoing", "always free"}:
        return "Active"
    if lower == "seasonal":
        return "Seasonal"
    ref = today or datetime.now(timezone.utc).date()
    try:
        exp_date = datetime.strptime(val, "%Y-%m-%d").date()
    except ValueError:
        return "Active"
    if exp_date < ref:
        return "Expired"
    if (exp_date - ref).days <= 14:
        return "Expiring Soon"
    return "Active"


def load_drops(csv_path: Path = CSV_PATH) -> list[dict[str, str]]:
    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        return [dict(r) for r in csv.DictReader(fh) if any(str(v or "").strip() for v in r.values())]


def write_drops(rows: list[dict[str, str]], csv_path: Path = CSV_PATH) -> None:
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDNAMES)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r.get(k, "") for k in FIELDNAMES})


_SOFT_404_RE = re.compile(r"\b(program has ended|offer has expired|no longer available|page not found|404 not found)\b", re.I)


def check_url_alive(url: str, timeout: int = 8) -> tuple[bool, str]:
    """Return ``(ok, detail)``. Checks GET body for soft-404s and treats 403/405/429 bot shields as reachable."""
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "Mozilla/5.0 FreeDev-Drops-Checker/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            snippet = resp.read(8192).decode("utf-8", errors="replace")
            if _SOFT_404_RE.search(snippet):
                return False, "Soft-404 / Expired Program text detected"
            return True, str(resp.status)
    except urllib.error.HTTPError as exc:
        if exc.code in {403, 405, 429}:
            return True, f"HTTP {exc.code} (reachable)"
        return False, f"HTTP {exc.code}"
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        return False, str(exc)


def write_rss_feed(rows: list[dict[str, str]], feed_path: Path = FEED_PATH) -> None:
    """Write an RSS 2.0 feed of active verified drops for bots & RSS readers."""
    pub_date = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    items_xml: list[str] = []
    for r in rows[:30]:
        if r.get("Status") == "Expired":
            continue
        title = html.escape(f"{r['Title']} ({r['Provider']}) — {r['Estimated Value']}")
        link = html.escape(r["Official URL"])
        desc = html.escape(f"[{r['Category']} | {r['Eligibility']}] {r['Notes']}")
        items_xml.append(
            f"  <item>\n"
            f"    <title>{title}</title>\n"
            f"    <link>{link}</link>\n"
            f"    <guid isPermaLink=\"true\">{link}</guid>\n"
            f"    <description>{desc}</description>\n"
            f"    <pubDate>{pub_date}</pubDate>\n"
            f"  </item>"
        )

    rss = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n'
        "<channel>\n"
        "  <title>FreeDev-Drops — Verified Free Developer Perks</title>\n"
        "  <link>https://hemant2ai.github.io/FreeDev-Drops/</link>\n"
        "  <description>Verified free AI APIs, cloud credits, student packs, and developer giveaways.</description>\n"
        + "\n".join(items_xml)
        + "\n</channel>\n</rss>\n"
    )
    feed_path.write_text(rss, encoding="utf-8")


def _replace_block(text: str, start: str, end: str, body: str) -> str:
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    return pattern.sub(f"{start}\n{body}\n{end}", text, count=1) if pattern.search(text) else text


def _esc(val: str) -> str:
    return val.replace("|", "\\|").replace("\n", " ").strip()


def update_readme(rows: list[dict[str, str]], readme_path: Path = README_PATH) -> None:
    if not readme_path.exists():
        return
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    by_status = Counter(r["Status"] for r in rows)
    by_cat = Counter(r["Category"] for r in rows)
    student_count = sum(1 for r in rows if "student" in r["Eligibility"].lower())

    stats_md = (
        f"- **Last Verified:** {today} (UTC)\n"
        f"- **Total Verified Perks & Free Drops:** {len(rows)} "
        f"(`{by_status['Active']}` active, `{by_status['Seasonal']}` seasonal, `{by_status['Expiring Soon']}` expiring soon)\n"
        f"- **Student-Focused Perks:** {student_count}\n"
        f"- **Categories:** " + ", ".join(f"{k} (`{v}`)" for k, v in by_cat.most_common())
    )

    lines = [
        "| Title | Provider | Category | Estimated Value | Eligibility | Card Required | Status | Claim |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        if r["Status"] == "Expired":
            continue
        lines.append(
            f"| **{_esc(r['Title'])}** | {_esc(r['Provider'])} | {_esc(r['Category'])} | "
            f"{_esc(r['Estimated Value'])} | {_esc(r['Eligibility'])} | `{_esc(r.get('Card Required') or 'No')}` | `{r['Status']}` | [Claim]({r['Official URL']}) |"
        )

    content = readme_path.read_text(encoding="utf-8")
    content = _replace_block(content, STATS_START, STATS_END, stats_md)
    content = _replace_block(content, TABLE_START, TABLE_END, "\n".join(lines))
    readme_path.write_text(content, encoding="utf-8")


def run_update(
    *,
    csv_path: Path = CSV_PATH,
    json_path: Path = JSON_PATH,
    oss_json_path: Path = OSS_JSON_PATH,
    feed_path: Path = FEED_PATH,
    readme_path: Path = README_PATH,
    check_links: bool = False,
    sync_oss: bool = False,
    today: date | None = None,
) -> dict[str, object]:
    rows = load_drops(csv_path)
    broken_links: list[str] = []
    warnings: list[str] = []

    today_iso = (today or datetime.now(timezone.utc).date()).isoformat()
    for r in rows:
        r["Status"] = compute_status(r.get("Expiry", ""), today=today)
        if not r.get("Card Required"):
            r["Card Required"] = "No"
        if check_links:
            ok, detail = check_url_alive(r["Official URL"])
            if ok:
                r["Last Verified"] = today_iso
            else:
                broken_links.append(f"{r['Title']} ({r['Official URL']}): {detail}")

    oss_count = 0
    if sync_oss:
        oss_items, oss_warnings = sync_oss_radar()
        warnings.extend(oss_warnings)
        if oss_items:
            write_oss_radar(oss_json_path, oss_items)
            oss_count = len(oss_items)

    write_drops(rows, csv_path)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    ref = today or datetime.now(timezone.utc).date()
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "as_of_date": ref.isoformat(),
        "total": len(rows),
        "broken_links": broken_links,
        "drops": rows,
    }
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    write_rss_feed(rows, feed_path)
    update_readme(rows, readme_path)

    return {
        "total": len(rows),
        "oss_count": oss_count,
        "by_status": dict(Counter(r["Status"] for r in rows)),
        "broken_links": broken_links,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Update FreeDev-Drops statuses, OSS radar, JSON, RSS, and README.")
    parser.add_argument("--check-links", action="store_true", help="Verify official URLs via HTTP HEAD.")
    parser.add_argument("--sync", action="store_true", help="Sync trending free-api / free-for-dev GitHub repos.")
    args = parser.parse_args(argv)

    summary = run_update(check_links=args.check_links, sync_oss=args.sync)
    print(f"Verified {summary['total']} developer drop(s): {summary['by_status']} (OSS radar: {summary['oss_count']})")
    for w in summary["warnings"]:  # type: ignore[attr-defined]
        print(f"Warning: {w}")
    for bad in summary["broken_links"]:  # type: ignore[attr-defined]
        print(f"Broken link: {bad}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
