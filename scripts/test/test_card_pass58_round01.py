"""Pass 58 round 01: the collection page always builds its card rows from the canonical 43-girl roster."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, ROSTER, MAP_ROSTER, read, mirror, grid_src, roster_rows

class T(unittest.TestCase):
    def test_page_uses_canonical_roster(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertEqual(read(ROSTER), read(MAP_ROSTER))
        grid = grid_src(src)
        for token in ("local canonical = {}", "for _, row in ipairs(Roster.all) do", "girls = canonical"):
            self.assertIn(token, grid, token)
        self.assertEqual(len(roster_rows()), 43)

if __name__ == "__main__":
    unittest.main(verbosity=2)
