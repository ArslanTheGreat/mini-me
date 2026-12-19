"""Pass 60 round 08: openPage always resets the collection scroll to the top before drawing."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_open_page_resets_scroll(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        fn = open_page_src(src)
        self.assertIn("scrollTopForFilter()", fn)
        self.assertLess(fn.index("page.Visible = true"), fn.index("scrollTopForFilter()"))
        self.assertLess(fn.index("scrollTopForFilter()"), fn.index("layoutFilters()"))
        self.assertLess(fn.index("scrollTopForFilter()"), fn.index("drawPageNow()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
