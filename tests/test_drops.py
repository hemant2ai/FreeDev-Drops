"""Unit tests and dataset integrity checks for FreeDev-Drops."""

from __future__ import annotations

import csv
import unittest
from datetime import date
from pathlib import Path

from filter import filter_drops
from stats import compute_stats
from updater import CSV_PATH, FIELDNAMES, compute_status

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


if __name__ == "__main__":
    unittest.main()
