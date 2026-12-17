"""World pass 5 round 7: BETA arena brazier bowl and fire must be muted like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_brazier_bowl_and_fire(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            bowl = next(l for l in s.splitlines() if 'local bowl = part(model, "Brazier bowl"' in l)
            self.assertIn("Enum.Material.Glass", bowl, str(p))
            self.assertIn("Color3.fromRGB(190, 100, 55)", bowl, str(p))
            start = s.index('local fire = Instance.new("PointLight")')
            block = s[start:start+350]
            self.assertIn("fire.Brightness = 0.9", block, str(p))
            self.assertIn("fire.Color = Color3.fromRGB(190, 105, 60)", block, str(p))
if __name__ == "__main__": unittest.main()
