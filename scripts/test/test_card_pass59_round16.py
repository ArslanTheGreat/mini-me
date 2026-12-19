"""Pass 59 round 16: the finds list reports each girl name, rank letter and rarity."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_finds_rows_report_rank(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn("table.insert(rows, { id = f.girl.id, name = f.girl.name, rank = f.girl.rank, rarity = f.girl.rarity, pos = f.pos, gem = f.gem })", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
