import copy
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from ingest.venue_validation import validate, unique_keys, REVIEW

ROOT = Path(__file__).resolve().parents[1]
class VenueReview(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "lt/holidays_2026.json").read_bytes())

    def test_production_scope(self):
        self.assertEqual(validate(self.data, 2026), [])
        self.assertIn("2026-02-16", self.data["exchange_holidays"])
        self.assertNotIn("2026-02-16", self.data["exchange_holidays_by_venue"]["XRIS"])
        self.assertIn("2026-11-18", self.data["exchange_holidays_by_venue"]["XRIS"])
        self.assertIn("2026-12-31", self.data["half_days"])
        for m in ("XVIL", "XRIS", "XTAL"):
            self.assertEqual(self.data["half_days_by_venue"][m], {})
            self.assertIn("2026-12-31", self.data["exchange_holidays_by_venue"][m])

    def test_missing_wrong_duplicate_bad_date_and_time(self):
        for key, value in (("exchange_holidays_by_venue", []),
                           ("exchange_holidays_by_venue", ["2026-11-18"] * 2),
                           ("exchange_holidays_by_venue", ["2027-11-18"]),
                           ("exchange_holidays_by_venue", ["2026-02-30"]),
                           ("half_days_by_venue", {"2026-11-18":"12:30"}),
                           ("half_days_by_venue", {"2026-02-16":"25:00"}),
                           ("half_days_by_venue", None)):
            with self.subTest(key=key, value=value):
                d = copy.deepcopy(self.data); d[key]["XRIS"] = value
                self.assertTrue(validate(d, 2026))
        del self.data["half_days_by_venue"]["XVIL"]
        self.assertTrue(validate(self.data, 2026))
        self.assertTrue(validate(self.data, 2027))

    def test_independent_fallback_of_each_map(self):
        d = dict(year=2028, timezone="Europe/Vilnius", exchange_holidays=["2028-01-04"],
                 half_days={"2028-01-05":"12:30"}, exchange_holidays_by_venue={"XRIS":["2028-01-05"]})
        self.assertTrue(validate(d))  # absent half-day override inherits global
        d["half_days_by_venue"] = {"XRIS": {}}
        self.assertEqual(validate(d), [])
        d["half_days_by_venue"]["XTAL"] = {"2028-01-04":"12:30"}
        self.assertTrue(validate(d))  # absent closure override inherits global

    def test_source_and_duplicates(self):
        with self.assertRaises(ValueError):
            json.loads('{"XRIS":[],"XRIS":[]}', object_pairs_hook=unique_keys)
        with TemporaryDirectory() as t:
            p = Path(t) / "review.json"
            data = json.loads(REVIEW.read_bytes()); data["url"] = "https://example.org/"
            p.write_text(json.dumps(data))
            self.assertTrue(validate(self.data, 2026, p))


class VenueReview2027(unittest.TestCase):
    """2027 against Nasdaq Baltic's published trading-holiday table, read 26 December 2026."""

    def setUp(self):
        self.data = json.loads((ROOT / "lt/holidays_2027.json").read_bytes())

    def test_matches_the_reviewed_table(self):
        self.assertEqual(validate(self.data, 2027), [])
        venues = self.data["exchange_holidays_by_venue"]
        self.assertEqual({m: len(v) for m, v in venues.items()}, {"XRIS": 10, "XTAL": 10, "XVIL": 11})
        for m in ("XVIL", "XRIS", "XTAL"):
            self.assertEqual(self.data["half_days_by_venue"][m], {})
            for day in ("2027-01-01", "2027-03-26", "2027-03-29", "2027-05-06", "2027-12-24", "2027-12-31"):
                self.assertIn(day, venues[m])

    def test_national_holidays_stay_with_their_own_venue(self):
        venues = self.data["exchange_holidays_by_venue"]
        self.assertIn("2027-02-16", venues["XVIL"]); self.assertNotIn("2027-02-16", venues["XRIS"])
        self.assertIn("2027-02-24", venues["XTAL"]); self.assertNotIn("2027-02-24", venues["XVIL"])
        self.assertIn("2027-11-18", venues["XRIS"]); self.assertNotIn("2027-11-18", venues["XTAL"])

    def test_no_weekend_in_a_venue_list(self):
        from datetime import date
        for m, days in self.data["exchange_holidays_by_venue"].items():
            self.assertTrue(all(date.fromisoformat(d).weekday() < 5 for d in days), m)

    def test_a_changed_venue_list_is_refused(self):
        d = copy.deepcopy(self.data)
        d["exchange_holidays_by_venue"]["XVIL"] = d["exchange_holidays_by_venue"]["XVIL"] + ["2027-11-02"]
        self.assertTrue(validate(d, 2027))
        d = copy.deepcopy(self.data)
        d["half_days_by_venue"]["XRIS"] = {"2027-12-30": "12:30"}
        self.assertTrue(validate(d, 2027))
