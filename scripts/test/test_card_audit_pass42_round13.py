"""Card audit pass 42 round 13: closePage guards the EdgeMenu attribute clear inside pcall."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import CARDS, read


class T(unittest.TestCase):
    def test_close_page_edge_clear_pcall(self) -> None:
        src = read(CARDS)
        block = src[src.index("closePage = function()"):src.index("local function openPage()")]
        guard = ('pcall(function()\n\t\tif playerGui:GetAttribute("EdgeMenu") == "CARDS" then\n'
                 '\t\t\tplayerGui:SetAttribute("EdgeMenu", nil)\n\t\tend\n\tend)')
        self.assertIn(guard, block)
        self.assertIn("page.Visible = false", block)
        self.assertIn("syncLayer()", block)
        self.assertLess(block.index("detailGirlId = nil"), block.index(guard))
        self.assertLess(block.index(guard), block.index("syncLayer()"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
