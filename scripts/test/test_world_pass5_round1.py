"""World pass 5 round 1: RusticLook lantern post light must sit at 1.15, not 1.25."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau", ROOT / "projects" / "hidden-gems" / "Server" / "RusticLook.luau"]
class T(unittest.TestCase):
    def test_lantern_post_brightness(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn("light.Brightness = big and 1.15 or 1.15", s, str(p))
            self.assertNotIn("light.Brightness = big and 1.25", s, str(p))
            self.assertRegex(s, r"light\.Brightness = big and [0-9.]+ or [0-9.]+")
if __name__ == "__main__": unittest.main()
