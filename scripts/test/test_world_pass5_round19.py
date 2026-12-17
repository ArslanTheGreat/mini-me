"""World pass 5 round 19: MineLifeClient screenWidth must reject NaN and infinite viewport widths in both copies."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau", ROOT / "projects" / "hidden-gems" / "Client" / "MineLifeClient.luau"]
class T(unittest.TestCase):
    def test_finite_screen_width(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            a = s.index("local function finiteNumber(value, fallback: number): number")
            b = s.index("local pickupHint = Instance.new", a)
            block = s[a:b]
            self.assertIn("value == value and value ~= math.huge and value ~= -math.huge", block, str(p))
            self.assertIn("local width = camera and camera.ViewportSize.X or 0", block, str(p))
            self.assertIn("width = finiteNumber(width, 0)", block, str(p))
            self.assertIn("if width <= 0 then\n\t\treturn 320\n\tend", block, str(p))
            self.assertIn("return width", block, str(p))
if __name__ == "__main__": unittest.main()
