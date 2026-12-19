"""Pass 58 round 06: choosing the Prism tier chip resets the collection scroll before redrawing two cards."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, count_tiers_src, roster_rows, tier_counts, grid_metrics

class T(unittest.TestCase):
    def test_prism_chip_resets_scroll(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        tier = count_tiers_src(src)
        self.assertIn("scrollTopForFilter()", tier)
        self.assertLess(tier.index("tierFilter = name"), tier.index("scrollTopForFilter()"))
        self.assertLess(tier.index("scrollTopForFilter()"), tier.index("drawPageNow()"))
        rows = roster_rows()
        self.assertEqual(tier_counts(rows)["Prism"], 2)
        self.assertEqual(grid_metrics(2, 296, 6)["rows"], 1)

if __name__ == "__main__":
    unittest.main(verbosity=2)
