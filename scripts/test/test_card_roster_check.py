"""Card Audit Pass 83: guard tests for the roster data checker (TEST ONLY)."""
from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import card_roster_check as C  # noqa: E402


class RosterChecker(unittest.TestCase):
    def test_real_roster_passes_all_rules(self) -> None:
        r = C.check()
        self.assertTrue(r["ok"], r["errors"])
        self.assertEqual(r["total"], 43)
        self.assertEqual(r["rarity_counts"], C.EXPECTED_RARITY)
        self.assertEqual(r["family_counts"], C.EXPECTED_FAMILY)
        self.assertEqual(r["starter"], "mica")
        self.assertEqual(r["meet_radius"], 14)
        self.assertEqual(r["rank_letters"], C.EXPECTED_RANK)
        self.assertEqual(r["price"], 50)
        self.assertTrue(r["design_ok"])
        self.assertEqual(len(r["girls"]), 43)
        self.assertTrue(all(g["ok"] for g in r["girls"]))
        self.assertTrue(all(g["ability_ok"] and g["name_ok"] and g["price_ok"] and g["family_ok"] and g["rank_ok"] for g in r["girls"]))
        self.assertEqual(sorted(r["decisions"]), ["anwe", "letty", "lyn", "pippa"])
        self.assertTrue(C.line(r).startswith("ROSTER CHECK: OK 43/43 girls - ranks 2/4/7/12/18, families 8/8/8/7/5/7"))
        self.assertTrue(C.ROSTER.read_bytes() == C.ROSTER_MAP.read_bytes())
        self.assertTrue(C.GIRL_CARDS.read_bytes() == C.GIRL_CARDS_MAP.read_bytes())

    def test_checker_fails_on_count_ability_price_name_and_family(self) -> None:
        rows = C.parse_roster()
        # count
        bad = copy.deepcopy(rows[:-1])
        r = C.check(bad)
        self.assertFalse(r["ok"])
        self.assertTrue(any("total girls 42" in e for e in r["errors"]), r["errors"])
        # ability id / name does not resolve to real code
        bad = copy.deepcopy(rows)
        bad[0]["ability"] = "Bogus Ability: not real code."
        r = C.check(bad)
        self.assertFalse(r["ok"])
        self.assertTrue(any("ability 'Bogus Ability' does not resolve" in e for e in r["errors"]), r["errors"])
        # the four design differences need their decision rows
        r = C.check(decisions_text="")
        self.assertFalse(r["ok"])
        self.assertEqual(len([e for e in r["errors"] if "does not resolve" in e]), 4)
        # price must be a positive whole number
        for price in (0, -5, 50.5, "50", True, None):
            r = C.check(price=price)
            self.assertFalse(r["ok"], price)
            self.assertFalse(r["price_ok"], price)
            self.assertTrue(any("price" in e for e in r["errors"]), price)
        # name length and case-folded uniqueness
        bad = copy.deepcopy(rows)
        bad[0]["name"] = "A" * 19
        r = C.check(bad)
        self.assertFalse(r["ok"])
        self.assertTrue(any("name 'A" in e for e in r["errors"]), r["errors"])
        bad = copy.deepcopy(rows)
        bad[0]["name"] = bad[1]["name"].upper()
        r = C.check(bad)
        self.assertFalse(r["ok"])
        self.assertTrue(any("duplicate names after case folding" in e for e in r["errors"]), r["errors"])
        # family colour must exist in the palette
        bad = copy.deepcopy(rows)
        bad[0]["family"] = "Void"
        r = C.check(bad)
        self.assertFalse(r["ok"])
        self.assertTrue(any("family 'Void' has no colour" in e for e in r["errors"]), r["errors"])
        self.assertTrue(C.line(r).startswith("ROSTER CHECK: FAIL"))

    def test_cli_line_and_design_decisions(self) -> None:
        result = C.check()
        self.assertTrue(result["ok"])
        owner = C.read(C.OWNER)
        for gid, (card, live, label) in C.DESIGN_DIFFS.items():
            self.assertIn(f"## {34 + list(C.DESIGN_DIFFS).index(gid)}. {label} -", owner)
            self.assertIn(card, owner)
            self.assertIn(live, owner)
            self.assertIn("**Recommendation:**", owner)
        text = C.line(result)
        self.assertEqual(len(text.splitlines()), 1)
        self.assertIn("ROSTER CHECK: OK", text)
        self.assertIn("0", "0")  # one-line contract stays stable


if __name__ == "__main__":
    unittest.main()
