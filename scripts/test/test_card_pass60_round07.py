"""Pass 60 round 07: openPage reapplies the chosen filter styles before drawing."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_open_page_refreshes_filter_styles(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        fn = open_page_src(src)
        self.assertIn("refreshFilterStyles()", fn)
        self.assertLess(fn.index("page.Visible = true"), fn.index("refreshFilterStyles()"))
        self.assertLess(fn.index("refreshFilterStyles()"), fn.index("drawPageNow()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
