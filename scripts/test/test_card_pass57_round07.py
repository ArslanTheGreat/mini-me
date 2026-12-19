"""Pass 57 round 07: the pending card chip hides under the page and returns on close."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import CLIENT, MAP_CLIENT, read, mirror, between

class T(unittest.TestCase):
    def test_chip_hidden_under_page(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        close = between(src, "closePage = function()", "local function openPage()")
        self.assertIn("syncRevealChip()", close)
        self.assertLess(close.index("page.Visible = false"), close.index("syncRevealChip()"))
        open_fn = between(src, "local function openPage()", "local function reflowVisibleDetail()")
        self.assertIn("syncRevealChip()", open_fn)
        self.assertLess(open_fn.index("page.Visible = true"), open_fn.index("syncRevealChip()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
