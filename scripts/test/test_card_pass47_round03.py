"""Pass 47 round 03: Meeting a girl updates the collection count and edge stack from fresh state."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_meet_updates_count_and_edge(self):
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = src[src.index("function refreshAllNow()"):src.index("-- Pass 90: the CARDS button is gone")]
        self.assertIn("if not ok or type(fresh) ~= \"table\" then", block)
        self.assertIn("fresh = state", block)
        self.assertIn("metCount += 1", src)
        self.assertIn("CardArt.binderSummary(metCount, total)", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
