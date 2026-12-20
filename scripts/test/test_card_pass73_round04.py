"""Page open path in source and run"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_page_open(self) -> None:
        doc_text(self)
        e2e_text(self)
        cl = read(CLIENT)
        self.assertIn('page.Name = "Collection"', cl)
        block = between(cl, "local function openPage()", "local function reflowVisibleDetail()")
        for token in ('playerGui:SetAttribute("EdgeMenu", "CARDS")', "page.Visible = true", "syncLayer()", "syncRevealChip()", "drawPageNow()"):
            self.assertIn(token, block, token)
        self.assertIn("_G.HG_openCards = togglePage", cl)
        r = e2e_run()
        self.assertIn("STEP 2 OK page_open", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
