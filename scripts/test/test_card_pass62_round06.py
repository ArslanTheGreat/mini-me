"""Pass 62 round 06: count refresh runs on page reopen and every draw after filter changes."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_refresh_calls(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        styles = refresh_styles_src(src)
        self.assertLess(styles.index("refreshTierCounts()"), styles.index("for fname, fb in pairs(tierButtons) do"))
        grid = src[src.index("function drawPageNow()"):src.index("local order = 0")]
        self.assertIn("refreshTierCounts()", grid)
        self.assertLess(grid.index("refreshTierCounts()"), grid.index("local list = type(state.girls)") if "for _, c in ipairs(scroll:GetChildren()) do" not in grid else grid.index("for _, c in ipairs(scroll:GetChildren()) do"))
        self.assertGreaterEqual(src.count("refreshTierCounts()"), 3)

if __name__ == "__main__":
    unittest.main(verbosity=2)
