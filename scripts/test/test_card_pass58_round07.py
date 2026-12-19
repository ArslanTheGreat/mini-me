"""Pass 58 round 07: choosing a family chip resets the scroll and the Rough filter still spans nine rows."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, count_families_src, roster_rows, tier_counts, grid_metrics

class T(unittest.TestCase):
    def test_family_chip_and_rough_rows(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        family = count_families_src(src)
        self.assertIn("scrollTopForFilter()", family)
        self.assertLess(family.index("familyFilter = name"), family.index("scrollTopForFilter()"))
        self.assertLess(family.index("scrollTopForFilter()"), family.index("drawPageNow()"))
        rows = roster_rows()
        self.assertEqual(tier_counts(rows)["Rough"], 18)
        self.assertEqual(grid_metrics(18, 296, 6)["rows"], 9)

if __name__ == "__main__":
    unittest.main(verbosity=2)
