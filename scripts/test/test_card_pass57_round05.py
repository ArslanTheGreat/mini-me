"""Pass 57 round 05: the collection page refuses to open under the reveal cinema."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import CLIENT, MAP_CLIENT, read, mirror, between

class T(unittest.TestCase):
    def test_open_page_guard(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        fn = between(src, "local function openPage()", "local function reflowVisibleDetail()")
        self.assertIn('if (cinema and cinema.Visible) or playerGui:GetAttribute("HG_RevealCardOpen") == true then', fn)
        self.assertIn("return false", fn)
        self.assertLess(fn.index("return false"), fn.index('playerGui:SetAttribute("EdgeMenu", "CARDS")'))

if __name__ == "__main__":
    unittest.main(verbosity=2)
