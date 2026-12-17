"""World pass 5 round 3: BETA VillageCavern mouth lamp must be muted Glass like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_mouth_lamp(self):
        for p in (BETA, MAP):
            s = p.read_text(encoding="utf-8")
            line = next(l for l in s.splitlines() if 'local mouthLamp = part(mouthModel, "Mouth lamp"' in l)
            self.assertIn("Enum.Material.Glass", line, str(p))
            self.assertIn("Color3.fromRGB(185, 146, 96)", line, str(p))
            self.assertIn("ml.Color = Color3.fromRGB(185, 146, 96)", s, str(p))
            self.assertIn("ml.Brightness = 1.1", s, str(p))
if __name__ == "__main__": unittest.main()
