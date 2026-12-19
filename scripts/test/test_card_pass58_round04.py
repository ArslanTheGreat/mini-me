"""Pass 58 round 04: the found counter reads the canonical roster total of 43 even when state girls are partial."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, grid_src, roster_rows

class T(unittest.TestCase):
    def test_found_counter_total_is_43(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = grid_src(src)
        self.assertIn("girls = canonical", grid)
        self.assertIn("local metCount, total = 0, 0", grid)
        self.assertLess(grid.index("girls = canonical"), grid.index("local metCount, total = 0, 0"))
        self.assertLess(grid.index("local metCount, total = 0, 0"), grid.index('countLabel.Text = string.format("%d / %d met", metCount, total)'))
        self.assertEqual(len(roster_rows()), 43)

if __name__ == "__main__":
    unittest.main(verbosity=2)
