"""Pass 12 round 17: the heritage rule drops from full stone to a quiet 0.5 line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass12Round17(unittest.TestCase):
    def test_heritage_rule_quiet(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = '\t\theritageRule.BackgroundTransparency = 0.5\n'
        self.assertIn(clean, body)
        self.assertLess(body.index('local heritageRule = frame(page, "Heritage rule"'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local heritageLine = text(page, "Heritage"'))
        self.assertEqual(body.count('heritageRule.BackgroundTransparency'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
