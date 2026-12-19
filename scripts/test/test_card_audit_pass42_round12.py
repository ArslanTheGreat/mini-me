"""Card audit pass 42 round 12: openPage guards the other close and bag hooks inside pcall."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import CARDS, read


class T(unittest.TestCase):
    def test_open_page_hook_pcalls(self) -> None:
        src = read(CARDS)
        block = src[src.index("local function openPage()"):src.index("local function togglePage(on)")]
        for token in (
            'if type(_G.HG_closePanels) == "function" then\n\t\tpcall(_G.HG_closePanels)\n\tend',
            'if _G.HG_bagOpen and type(_G.HG_openBag) == "function" then\n\t\tpcall(_G.HG_openBag)\n\tend',
            "page.Visible = true",
            'playerGui:SetAttribute("EdgeMenu", "CARDS")',
            "syncLayer()",
            "layoutFilters()",
            "drawPageNow()",
        ):
            self.assertIn(token, block, token)
        self.assertLess(block.index("pcall(_G.HG_closePanels)"), block.index("page.Visible = true"))
        self.assertLess(block.index("pcall(_G.HG_openBag)"), block.index("page.Visible = true"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
