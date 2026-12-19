"""Pass 60 round 04: the reveal cinema keeps the first girl open and refuses a second open."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_reveal_keeps_first_girl_open(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        play = between(src, "playReveal = function(girlId)", "revealChip.Activated:Connect(function()")
        self.assertIn("if cinema.Visible then\n\t\treturn false\n\tend", play)
        self.assertLess(play.index("if cinema.Visible then"), play.index("cinemaToken += 1"))
        announce = between(src, "local function announceCard(girlId)", "local cinemaToken = 0")
        self.assertIn("if not table.find(pendingAfter, girlId) then", announce)
        self.assertIn("announceCard(nextId)", end_reveal_src(src))

if __name__ == "__main__":
    unittest.main(verbosity=2)
