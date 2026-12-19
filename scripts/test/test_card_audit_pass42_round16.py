"""Card audit pass 42 round 16: openPage marks EdgeMenu CARDS before showing the page so cards hide first."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import CARDS, read


class T(unittest.TestCase):
    def test_open_page_marks_edge_menu_before_visible(self) -> None:
        src = read(CARDS)
        block = src[src.index("local function openPage()"):src.index("local function togglePage(on)")]
        marker = 'playerGui:SetAttribute("EdgeMenu", "CARDS")'
        self.assertIn(marker, block)
        self.assertIn("page.Visible = true", block)
        self.assertLess(block.index(marker), block.index("page.Visible = true"))
        self.assertLess(block.index("page.Visible = true"), block.index("syncLayer()"))
        close = src[src.index("closePage = function()"):src.index("local function openPage()")]
        self.assertIn('if playerGui:GetAttribute("EdgeMenu") == "CARDS" then', close)
        self.assertIn('playerGui:SetAttribute("EdgeMenu", nil)', close)


if __name__ == "__main__":
    unittest.main(verbosity=2)
