"""Pass 47 round 20: A malformed live state payload cannot break the card redraw with red Output."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_refresh_redraw_guarded(self):
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = src[src.index("function refreshAllNow()"):src.index("-- Pass 90: the CARDS button is gone")]
        self.assertIn("local edgeOk = pcall(drawEdge)", block)
        self.assertIn("local pageOk = pcall(drawPageNow)", block)
        self.assertIn("local ok, fresh = pcall(function()", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
