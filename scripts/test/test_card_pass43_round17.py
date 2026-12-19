"""Pass 43 round 17: reopening the visible page refreshes an open detail layout."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import CARDS, MAP_CARDS, read, mirror


class T(unittest.TestCase):
    def test_toggle_reflows_detail(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        block = src[src.index("local function togglePage(on)"):src.index("_G.HG_openCards = togglePage")]
        self.assertIn("if page.Visible then\n\t\t\tlayoutFilters()\n\t\t\tdrawPageNow()", block)
        self.assertIn("if detail and detail.Visible then\n\t\t\t\tlayoutDetail()\n\t\t\tend", block)
        self.assertLess(block.index("drawPageNow()"), block.index("layoutDetail()"))
        self.assertLess(block.index("layoutDetail()"), block.index("\t\telse\n\t\t\topenPage()"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
