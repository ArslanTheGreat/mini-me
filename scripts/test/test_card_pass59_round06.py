"""Pass 59 round 06: the reveal chip ignores hidden repeat or third taps after the reveal opens."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_hidden_chip_tap_ignored(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        tap = tap_src(src)
        guard = "if not revealChip.Visible then\n\t\treturn\n\tend"
        self.assertIn(guard, tap)
        self.assertLess(tap.index(guard), tap.index("revealChip.Visible = false"))
        self.assertLess(tap.index(guard), tap.index("local id = pendingGirl"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
