"""World pass 5 round 4: BETA VillageCavern shaft lanterns must be muted Glass with 0.9 glow like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_shaft_lanterns(self):
        for p in (BETA, MAP):
            s = p.read_text(encoding="utf-8")
            line = next(l for l in s.splitlines() if 'local lamp = part(shaft, "Shaft lantern"' in l)
            self.assertIn("Enum.Material.Glass", line, str(p))
            self.assertIn("Color3.fromRGB(185, 148, 92)", line, str(p))
            self.assertIn("glow.Brightness = 0.9", s, str(p))
            self.assertIn("glow.Color = Color3.fromRGB(185, 148, 96)", s, str(p))
if __name__ == "__main__": unittest.main()
