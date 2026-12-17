"""World pass 5 round 9: BETA seam cut face must use the map dark formula, not a white lerp."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_pale_formula(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local pale = tier.seamColor:Lerp(Color3.fromRGB(72, 74, 80), 0.70)", s, str(p))
            self.assertNotIn("Lerp(Color3.fromRGB(255, 255, 255), 0.45)", s, str(p))
if __name__ == "__main__": unittest.main()
