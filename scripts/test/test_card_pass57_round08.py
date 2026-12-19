"""Pass 57 round 08: playReveal refuses to replace a cinema that is already open."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import CLIENT, MAP_CLIENT, read, mirror, between

class T(unittest.TestCase):
    def test_play_reveal_cinema_guard(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        play = between(src, "playReveal = function(girlId)", "revealChip.Activated:Connect")
        self.assertIn("if cinema.Visible then\n\t\treturn false\n\tend", play)
        self.assertIn("return true", play)
        self.assertLess(play.index("if cinema.Visible then"), play.index("cinemaCard:ClearAllChildren()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
