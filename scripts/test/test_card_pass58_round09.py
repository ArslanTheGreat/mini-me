"""Pass 58 round 09: the scroll helpers reset both axes and clamp both ends with finite guards."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror

class T(unittest.TestCase):
    def test_scroll_helpers_reset_and_clamp(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local scrollTopForFilter", src)
        self.assertIn("local clampCollectionScroll", src)
        self.assertIn("scrollTopForFilter = function()\n\tif scroll then\n\t\tscroll.CanvasPosition = Vector2.zero", src)
        self.assertIn("clampCollectionScroll = function()", src)
        block = src[src.index("clampCollectionScroll = function()"):src.index("local function layoutFilters()")]
        for token in ("if cur ~= cur or cur == math.huge or cur == -math.huge then", "CardArt.scrollClamp(cur, canvasH, viewH)"):
            self.assertIn(token, block, token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
