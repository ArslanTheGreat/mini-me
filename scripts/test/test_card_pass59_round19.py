"""Pass 59 round 19: the eight mine-mouth plinths report the right girl name and rank letter."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_cave_plinths_names_and_ranks(self) -> None:
        rows = roster_rows()
        for girl_id, (name, rank) in CAVE_EXPECTED.items():
            row = next(r for r in rows if r["id"] == girl_id)
            self.assertEqual(row["zone"], "cave")
            self.assertEqual(row["name"], name)
            self.assertEqual(girl_rank(rows, girl_id), rank)
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn("rank = f.girl.rank", src)
        self.assertIn("label.Text = g.name .. \"  -  \" .. g.rank .. \" \" .. g.rarity", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
