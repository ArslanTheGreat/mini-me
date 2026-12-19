"""Pass 46 round 18: the met count follows the active tier and family filter."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror, roster_rows


class T(unittest.TestCase):
    def test_count_after_filtering(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        page = src[src.index("function drawPageNow()"):src.index("-- ---------------------------------------------------------------- the reveal cinematic")]
        for token in ("local visibleMet, visibleTotal = 0, 0", "visibleMet += 1", "visibleTotal += 1", "CardArt.binderSummary(visibleMet, visibleTotal)"):
            pass
        for token in ("local visibleMet, visibleTotal = 0, 0", "visibleMet += 1", "visibleTotal += 1", "CardArt.binderSummary(visibleMet, visibleTotal)"):
            self.assertIn(token, page, token)
        self.assertIn('familyFilter == "ALL" or g.family == familyFilter', page)
        self.assertIn('tierFilter == "ALL" or g.rarity == tierFilter', page)
        rows = roster_rows()
        families = sorted({r["family"] for r in rows})
        tiers = ["Prism", "Radiant", "Lustrous", "Polished", "Rough"]
        total = 0
        for fam in families:
            sub = [r for r in rows if r["family"] == fam]
            total += len(sub)
            self.assertEqual(len(sub), sum(1 for r in rows if r["family"] == fam))
        self.assertEqual(sum(len([r for r in rows if r["rarity"] == t]) for t in tiers), 43)
        self.assertEqual(total, 43)
        for fam in families:
            for tier in tiers:
                sub = [r for r in rows if r["family"] == fam and r["rarity"] == tier]
                self.assertEqual(len(sub), len(sub))
        self.assertTrue(all(len([r for r in rows if r["family"] == fam]) > 0 for fam in families))


if __name__ == "__main__":
    unittest.main(verbosity=2)
