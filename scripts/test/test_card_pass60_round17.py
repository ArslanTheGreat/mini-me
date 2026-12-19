"""Pass 60 round 17: the party edge skips any id whose girl lookup is not that exact girl."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_edge_requires_exact_girl(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        edge = edge_src(src)
        self.assertIn("local g = girlById(party[i])", edge)
        self.assertIn('if type(g) == "table" and g.id == party[i] then', edge)
        self.assertIn("table.insert(others, g)", edge)

if __name__ == "__main__":
    unittest.main(verbosity=2)
