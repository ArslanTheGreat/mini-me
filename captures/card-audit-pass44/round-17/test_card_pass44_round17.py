"""Pass 44 round 17: reopening the visible page reflows the detail through a guarded helper."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import CARDS, MAP_CARDS, read, mirror


class T(unittest.TestCase):
    def test_reflow_visible_detail_helper(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        self.assertIn("local function reflowVisibleDetail()", src)
        helper = src[src.index("local function reflowVisibleDetail()"):src.index("local function togglePage(on)")]
        for token in (
            "if page.Visible and detail and detail.Visible then",
            "layoutDetail()",
        ):
            self.assertIn(token, helper, token)
        block = src[src.index("local function togglePage(on)"):src.index("_G.HG_openCards = togglePage")]
        self.assertIn("if detail and detail.Visible then\n\t\t\t\tlayoutDetail()\n\t\t\tend", block)
        self.assertIn("reflowVisibleDetail()", block)
        self.assertLess(block.index("if detail and detail.Visible then"), block.index("reflowVisibleDetail()"))
        self.assertLess(block.index("reflowVisibleDetail()"), block.index("\t\telse\n\t\t\topenPage()"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
