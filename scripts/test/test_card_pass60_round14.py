"""Pass 60 round 14: B during a reveal does not replay or end the reveal."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_b_does_not_replay_reveal(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = b_handler_src(src)
        self.assertNotIn("playReveal", block)
        self.assertNotIn("RevealEv", block)
        self.assertNotIn("endReveal", block)
        self.assertNotIn('SetAttribute("HG_RevealCardOpen"', block)
        self.assertIn('print(string.format("[Companions] floating cards %s", cardsOn and "on" or "off"))', block)

if __name__ == "__main__":
    unittest.main(verbosity=2)
