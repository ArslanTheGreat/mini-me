"""Pass 59 round 12: an old flat numeric bond applies to the starter and stays clamped."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_flat_bond_migrates(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        save = saved_src(src)
        self.assertIn('if type(c.bond) == "number" then\n\t\trawBond = { [STARTER] = finiteNumber(c.bond, 0) }\n\tend', save)
        self.assertIn("local bar = g.bondMax or BOND_MAX", save)
        self.assertIn("if amount > bar then amount = bar end", save)

if __name__ == "__main__":
    unittest.main(verbosity=2)
