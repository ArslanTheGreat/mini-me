"""Pass 47 round 17: A live refresh keeps the detail panel visible for the same girl."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_detail_stays_open_on_refresh(self):
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = src[src.index("openDetail = function(target)"):src.index("function drawPageNow()")]
        self.assertIn("detail.Visible = true", block)
        self.assertIn("if keepDetailY ~= nil then", block)
        self.assertGreater(block.index("if keepDetailY ~= nil then"), block.index("CardArt.page(detailPage, row"))
        self.assertLess(block.index("if keepDetailY ~= nil then"), block.index("drawPageNow()"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
