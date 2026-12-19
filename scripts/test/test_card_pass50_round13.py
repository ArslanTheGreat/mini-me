"""Pass 50 round 13: companion card resolves roster and live fields before its signature."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_companion_resolves_live_row(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = between(src, "local function refreshCardArt()", "local function overlayOpen()")
        self.assertIn("local girl = girlById(c.girlId)", block)
        self.assertIn("local rosterRow = CardArt.byId[girl.id]", block)
        self.assertIn("girl = CardArt.liveRow(girl, rosterRow)", block)
        self.assertLess(block.index("girl = CardArt.liveRow(girl, rosterRow)"), block.index("local sig ="))
        self.assertIn("if sig ~= c.sig then", block)
        self.assertIn("holder:ClearAllChildren()", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
