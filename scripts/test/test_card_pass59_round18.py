"""Pass 59 round 18: the world find label prints the girl name and the rank letter."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_plinth_label_has_rank(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn('label.Text = g.name .. "  -  " .. g.rank .. " " .. g.rarity', src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
