"""Pass 47 round 16: Saving a party or bond change catches save failures with no red Output."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_persist_pcall(self):
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        block = src[src.index("local function persist(player)"):src.index("local revealEvent = nil")]
        self.assertIn("local saveOk = pcall(function()", block)
        self.assertIn("Save.push(player)", block)
        self.assertIn("Save.save(player)", block)
        self.assertIn("if not saveOk then\n\t\t\treturn false\n\t\tend", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
