"""Pass 57 round 06: opening a detail card while the reveal cinema is visible is refused."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import CLIENT, MAP_CLIENT, read, mirror, between

class T(unittest.TestCase):
    def test_open_detail_guard(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        fn = between(src, "openDetail = function(target)", "function drawPageNow()")
        self.assertIn("if cinema and cinema.Visible then", fn)
        self.assertLess(fn.index("if cinema and cinema.Visible then"), fn.index("local girl = nil"))
        self.assertLess(fn.index("if cinema and cinema.Visible then"), fn.index("detail.Visible = true"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
