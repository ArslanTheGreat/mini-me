"""Card audit pass 41 round 10: closePage hides an open detail and clears detailGirlId."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import CARDS, read


class T(unittest.TestCase):
    def test_close_page_clears_detail(self) -> None:
        src = read(CARDS)
        block = src[src.index("closePage = function()"):src.index("local function openPage()")]
        self.assertIn("page.Visible = false", block)
        self.assertIn("if detail then\n\t\tdetail.Visible = false\n\tend", block)
        self.assertIn("detailGirlId = nil", block)
        self.assertLess(block.index("page.Visible = false"), block.index("detailGirlId = nil"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
