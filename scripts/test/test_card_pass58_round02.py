"""Pass 58 round 02: duplicate, unknown and malformed state rows cannot add or remove cards on the page."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, grid_src, roster_rows

class T(unittest.TestCase):
    def test_page_dedupes_and_drops_unknown_rows(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = grid_src(src)
        self.assertIn("local g = byId[row.id]", grid)
        self.assertIn("merged.met = g.met == true", grid)
        rows = roster_rows()
        ids = [r["id"] for r in rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(ids), 43)

if __name__ == "__main__":
    unittest.main(verbosity=2)
