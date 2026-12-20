"""Card Audit Pass 82: every drawn fallback card shape stays inside its card box at both real sizes."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import card_box_check  # noqa: E402


class DrawnCardBox(unittest.TestCase):
    def test_all_43_drawn_cards_inside_at_132_and_264(self) -> None:
        result = card_box_check.check()
        self.assertTrue(result["ok"], result.get("bad", [])[:3])
        self.assertEqual(result["girls"], 43)
        self.assertEqual(result["checked"], 86)
        self.assertEqual(result["outside"], 0, "no card shape may sit outside the card box")
        self.assertTrue(result["marks_ok"], "crest, letter badge and name must sit inside the card box")
        for g in result["results"]:
            for size, row in g["sizes"].items():
                self.assertTrue(row["drawn"], (g["id"], size))
                self.assertTrue(row["crest_inside"], (g["id"], size, "crest"))
                self.assertTrue(row["letter_inside"], (g["id"], size, "letter"))
                self.assertTrue(row["name_inside"], (g["id"], size, "name"))
                self.assertEqual(row["outside"], [], (g["id"], size))

    def test_box_checker_line_reports_ok_and_fail(self) -> None:
        ok = {"ok": True, "girls": 43, "outside": 0, "marks_ok": True, "checked": 86, "bad": []}
        self.assertIn("CARD BOX CHECK: OK 43/43", card_box_check.line(ok))
        bad = {"ok": False, "outside": 1, "marks_ok": True, "checked": 86, "bad": [{"id": "x"}]}
        self.assertIn("CARD BOX CHECK: FAIL", card_box_check.line(bad))


if __name__ == "__main__":
    unittest.main(verbosity=2)
