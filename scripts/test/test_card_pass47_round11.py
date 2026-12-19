"""Pass 47 round 11: CardArt.liveRow merges fresh state over the roster row and guards bad input."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_live_row_helper(self):
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("local function liveRow(live, fallback)", src)
        self.assertIn("CardArt.liveRow = liveRow", src)
        block = src[src.index("local function liveRow(live, fallback)"):src.index("CardArt.liveRow = liveRow")]
        for token in ("type(fallback) == \"table\"", "type(live) == \"table\"", "for key, value in pairs(fallback) do", "for key, value in pairs(live) do", "copy[key] = value", "name", "ability", "level", "bond", "met", "revealed"):
            self.assertIn(token, block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
