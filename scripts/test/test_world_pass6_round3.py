"""World pass 6 round 3: RusticLook map copy realigns with BETA dim air."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "RusticLook.luau"
class T(unittest.TestCase):
    def test_map_copy_realigned(self):
        s = B.read_text(encoding="utf-8")
        self.assertIn("colour = Color3.fromRGB(150, 142, 130)", s)
        self.assertIn("density = 0.26", s)
        self.assertEqual(s, M.read_text(encoding="utf-8"))
if __name__ == "__main__": unittest.main()
