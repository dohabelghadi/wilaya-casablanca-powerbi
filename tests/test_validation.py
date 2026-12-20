import datetime as dt
import json
import unittest
from pathlib import Path

from scripts.validate_data import DATA, audit, date, delay, grouped_channel, unique_rows

class TestTransformations(unittest.TestCase):
    def test_french_dates(self):
        self.assertEqual(date("04/01/2024"), dt.date(2024, 1, 4))
        self.assertEqual(date("08-01-2024"), dt.date(2024, 1, 8))
        self.assertEqual(date(45668), dt.date(2025, 1, 11))

    def test_null_and_zero_delay(self):
        self.assertIsNone(delay("04/01/2024", None))
        self.assertEqual(delay("04/01/2024", "04/01/2024"), 0)

    def test_duplicate_rules(self):
        self.assertEqual(len(unique_rows([{"id": "a"}, {"id": "a"}], "id")), 1)
        with self.assertRaises(ValueError):
            unique_rows([{"id": "a", "v": 1}, {"id": "a", "v": 2}], "id")

    def test_channels(self):
        self.assertEqual(grouped_channel(None), "Autres canaux")
        self.assertEqual(grouped_channel("Portail Chikaya"), "Portail Chikaya")

class TestOriginalWorkbooks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit(DATA)

    def test_24_global_kpis(self):
        self.assertEqual(self.result["checks_passed"], 24)
        self.assertEqual(self.result["checks_total"], 24)

    def test_grains_and_dimensions(self):
        q = self.result["source_quality"]
        self.assertEqual(self.result["source_workbooks"], 15)
        self.assertEqual(q["identical_duplicates_removed"], 45)
        self.assertEqual(q["quarterly_observations"], 773)
        self.assertEqual(q["quarterly_missing"], 187)
        self.assertTrue(all(q["dimension_key_checks"].values()))

    def test_saved_validation_snapshot(self):
        expected = json.loads((Path(__file__).resolve().parents[1] / "validation/results.json").read_text(encoding="utf-8"))
        self.assertEqual(self.result, expected)
