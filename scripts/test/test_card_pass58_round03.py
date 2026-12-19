"""Pass 58 round 03: page cards keep roster order and roster-controlled family/rarity fields."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, grid_src

class T(unittest.TestCase):
    def test_page_roster_order(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = grid_src(src)
        for token in ("merged.family = row.family", "merged.rarity = row.rarity", "table.insert(canonical, merged)"):
            self.assertIn(token, grid, token)
        self.assertLess(grid.index("girls = canonical"), grid.index("local order = 0"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
