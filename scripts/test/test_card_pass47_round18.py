"""Pass 47 round 18: Open detail restores its clamped scroll position after a live redraw."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_detail_scroll_restored_clamped(self):
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = src[src.index("openDetail = function(target)"):src.index("function drawPageNow()")]
        tail = block[block.index("if keepDetailY ~= nil then"):]
        self.assertIn("detailScroll.CanvasPosition = Vector2.new(0, math.max(0, math.min(", tail)
        self.assertIn("keepDetailY", tail)


if __name__ == "__main__":
    unittest.main(verbosity=2)
