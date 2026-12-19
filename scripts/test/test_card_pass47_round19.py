"""Pass 47 round 19: Open detail refresh reads fresh bond and level from live state."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_detail_live_bond_level(self):
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = src[src.index("openDetail = function(target)"):src.index("function drawPageNow()")]
        self.assertIn("local bondValue = CardArt.bondFraction(girl.bond)", block)
        self.assertIn("row = CardArt.liveRow(girl, row)", block)
        self.assertLess(block.index("row = CardArt.liveRow(girl, row)"), block.index("local bondValue = CardArt.bondFraction(girl.bond)"))
        self.assertIn("count = girl.level", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
