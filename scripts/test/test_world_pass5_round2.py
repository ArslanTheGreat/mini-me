"""World pass 5 round 2: ToolInput lantern light must sit at 1.15, not 1.4."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "ToolInput.luau", ROOT / "projects" / "hidden-gems" / "Client" / "ToolInput.luau"]
class T(unittest.TestCase):
    def test_lantern_light_brightness(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            a = s.index("local function showLantern")
            b = s.index("local function showSpyglass", a)
            block = s[a:b]
            self.assertIn("lanternLight.Brightness ~= 1.15", block, str(p))
            self.assertIn("lanternLight.Brightness = 1.15", block, str(p))
            self.assertIn("light.Brightness = 1.15", block, str(p))
            self.assertNotIn("1.4", block, str(p))
            self.assertIn("light.Range = 22", block, str(p))
if __name__ == "__main__": unittest.main()
