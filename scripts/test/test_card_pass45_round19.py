"""Pass 45 round 19: the open detail girl gets a selected-card highlight in the collection grid."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import CLIENT, MAP_CLIENT, read, mirror


class T(unittest.TestCase):
    def test_selected_card_highlight(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local selected = detail and detail.Visible and detailGirlId ~= nil and girl.id == detailGirlId", src)
        self.assertIn('slot:SetAttribute("CardSelected", selected)', src)
        self.assertIn('selectedCap.Name = "Selected cap"', src)
        self.assertIn('selectedFoot.Name = "Selected foot"', src)
        open_block = src[src.index("openDetail = function(target)"):src.index("function drawPageNow()")]
        self.assertLess(open_block.index("CardArt.page(detailPage, row"), open_block.index("drawPageNow()"))
        close_block = src[src.index('detailClose.Activated:Connect(function()'):src.index("detailScroll = Instance.new(\"ScrollingFrame\")")]
        self.assertIn("drawPageNow()", close_block)
        self.assertIn("detail.Visible = false", close_block)
        self.assertIn("detailGirlId = nil", close_block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
