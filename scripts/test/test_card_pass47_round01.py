"""Pass 47 round 01: Refresh after a state push still redraws cards when StateFn fails."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_refresh_survives_state_fetch_failure(self):
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = src[src.index("function refreshAllNow()"):src.index("-- Pass 90: the CARDS button is gone")]
        self.assertIn("local ok, fresh = pcall(function()", block)
        self.assertIn("if ok and type(fresh) == \"table\" then", block)
        self.assertLess(block.index("pcall(drawEdge)"), block.index("pcall(drawPageNow)"))
        self.assertLess(block.index("pcall(drawPageNow)"), block.index("openDetail(detailGirlId)"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
