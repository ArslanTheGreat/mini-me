"""Pass 46 round 03: the close area stays active on top and closes the detail or collection page."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror


class T(unittest.TestCase):
    def test_close_buttons_active_and_top(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local function addClosePad(parent, button, zIndex, onTap)", src)
        self.assertIn("pad.Active = true", src)
        self.assertIn("pad.AutoButtonColor = false", src)
        self.assertIn("pad.Size = UDim2.fromOffset(CloseButton.W + 12, CardArt.TOUCH_MIN)", src)
        page = src[src.index("local pageClose = CloseButton.make(page)"):src.index("-- family filter")]
        self.assertIn('addClosePad(page, pageClose, 33, function()', page)
        detail = src[src.index("local detailClose = CloseButton.make(detailPanel)"):src.index("detailScroll = Instance.new(\"ScrollingFrame\")")]
        self.assertIn("detailClose.Active = true", detail)
        self.assertIn("detailClose.ZIndex = 39", detail)
        self.assertIn('addClosePad(detailPanel, detailClose, 40, function()', detail)


if __name__ == "__main__":
    unittest.main(verbosity=2)
