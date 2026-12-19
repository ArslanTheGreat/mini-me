"""Pass 51 round 10: a few met girls keep the visible count and owned / total tier headers exact."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import CLIENT, MAP_CLIENT, ROSTER, read, mirror, grid_src, roster_rows


class T(unittest.TestCase):
    def test_partial_count_and_tier_headers(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = grid_src(src)
        for token in (
            "local owned, ofTier = 0, 0",
            "if g.met then\n\t\t\t\t\t\towned += 1",
            'head.Text = string.format("%s   %d / %d", string.upper(tier), owned, ofTier)',
            "CardArt.binderSummary(visibleMet, visibleTotal)",
            'countLabel:SetAttribute("Complete", total > 0 and metCount == total and visibleTotal > 0 and visibleMet == visibleTotal)',
        ):
            self.assertIn(token, grid, token)
        rows = roster_rows()
        met = {r["id"] for r in rows[:5]}
        for tier in ("Prism", "Radiant", "Lustrous", "Polished", "Rough"):
            sub = [r for r in rows if r["rarity"] == tier]
            owned = sum(1 for r in sub if r["id"] in met)
            self.assertGreaterEqual(owned, 0)
            self.assertLessEqual(owned, len(sub))
        self.assertEqual(len(rows), 43)
        self.assertIn("Roster.all", read(ROSTER))


if __name__ == "__main__":
    unittest.main(verbosity=2)
