"""Unit tests and dataset integrity checks for FreeDev-Drops."""

from __future__ import annotations

import csv
import tempfile
import unittest
from datetime import date
from pathlib import Path

from filter import filter_drops
from process_suggestion import append_drop_if_new, build_drop_from_issue
from stats import compute_stats
from sync_drops import sync_oss_radar
from updater import CSV_PATH, FIELDNAMES, compute_status, write_rss_feed

ROOT = Path(__file__).resolve().parents[1]


class TestFreeDevDrops(unittest.TestCase):
    def test_drops_csv_schema_and_official_https_urls(self) -> None:
        with CSV_PATH.open("r", newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            self.assertEqual(reader.fieldnames, FIELDNAMES)
            rows = list(reader)

        self.assertGreaterEqual(len(rows), 40)
        seen_urls: set[str] = set()
        for idx, row in enumerate(rows, start=2):
            self.assertTrue(row["Title"], f"Row {idx} missing Title")
            self.assertTrue(row["Provider"], f"Row {idx} missing Provider")
            url = row["Official URL"]
            self.assertTrue(url.startswith("https://"), f"Row {idx} must use https://: {url}")
            self.assertNotIn(url, seen_urls, f"Duplicate URL on row {idx}: {url}")
            seen_urls.add(url)

    def test_status_computation(self) -> None:
        ref = date(2026, 11, 28)
        self.assertEqual(compute_status("Ongoing", today=ref), "Active")
        self.assertEqual(compute_status("Seasonal", today=ref), "Seasonal")
        self.assertEqual(compute_status("2026-12-05", today=ref), "Expiring Soon")
        self.assertEqual(compute_status("2026-10-01", today=ref), "Expired")

    def test_filter_and_stats(self) -> None:
        with CSV_PATH.open("r", newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        student_drops = filter_drops(rows, eligibility="Students")
        self.assertGreater(len(student_drops), 5)
        ai_drops = filter_drops(rows, category="AI & LLMs")
        self.assertGreater(len(ai_drops), 3)

        summary = compute_stats(CSV_PATH)
        self.assertEqual(summary["total"], len(rows))

    def test_process_suggestion_issue_and_dedupe(self) -> None:
        issue_body = (
            "### Perk / Program Title\n\nCloudflare R2 Free Tier\n\n"
            "### Official Provider\n\nCloudflare\n\n"
            "### Category\n\nCloud & Hosting\n\n"
            "### Estimated Value\n\n10 GB Free Monthly\n\n"
            "### Eligibility\n\nEveryone\n\n"
            "### Expiry (Ongoing, Seasonal, or YYYY-MM-DD)\n\nOngoing\n\n"
            "### Official URL (https://...)\n\nhttps://www.cloudflare.com/developer-platform/r2/\n\n"
            "### Notes (Why it is useful)\n\nZero-egress object storage free tier.\n"
        )
        drop = build_drop_from_issue(issue_body)
        self.assertEqual(drop["Title"], "Cloudflare R2 Free Tier")
        self.assertEqual(drop["Status"], "Active")

        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "drops.csv"
            csv_path.write_text(",".join(FIELDNAMES) + "\n", encoding="utf-8")
            self.assertTrue(append_drop_if_new(drop, csv_path=csv_path))
            self.assertFalse(append_drop_if_new(drop, csv_path=csv_path))

            rss_path = Path(tmp) / "feed.xml"
            write_rss_feed([drop], feed_path=rss_path)
            self.assertIn("Cloudflare R2 Free Tier", rss_path.read_text(encoding="utf-8"))

    def test_sync_oss_radar_mocked(self) -> None:
        items, warnings = sync_oss_radar(
            fetch_fn=lambda _: {
                "items": [
                    {
                        "full_name": "ripienaar/free-for-dev",
                        "stargazers_count": 90000,
                        "description": "Free SaaS list for developers",
                        "html_url": "https://github.com/ripienaar/free-for-dev",
                        "pushed_at": "2026-11-20T00:00:00Z",
                    }
                ]
            }
        )
        self.assertEqual(warnings, [])
        self.assertEqual(len(items), 1)

    def test_no_card_filter_excludes_card_required(self) -> None:
        with CSV_PATH.open("r", newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        no_card = filter_drops(rows, no_card=True)
        self.assertGreater(len(no_card), 30)
        self.assertTrue(all(r.get("Card Required") != "Yes" for r in no_card))


if __name__ == "__main__":
    unittest.main()
