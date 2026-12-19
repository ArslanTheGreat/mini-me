"""Pass 47 round 05: Open detail keeps its open state and scroll position across a refresh."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_detail_keeps_scroll_pointer(self):
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = src[src.index("openDetail = function(target)"):src.index("function drawPageNow()")]
        self.assertIn("local keepDetailY = nil", block)
        self.assertIn("keepDetailY = detailScroll.CanvasPosition.Y", block)
        self.assertLess(block.index("keepDetailY = detailScroll.CanvasPosition.Y"), block.index("layoutDetail()"))
        self.assertGreater(block.index("CardArt.page(detailPage, row"), block.index("layoutDetail()"))
        self.assertIn("if keepDetailY ~= nil then", block)
        self.assertGreater(block.index("if keepDetailY ~= nil then"), block.index("CardArt.page(detailPage, row"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
