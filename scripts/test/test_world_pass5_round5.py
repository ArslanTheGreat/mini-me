"""World pass 5 round 5: BETA beacon cap must be muted Glass 0.70 like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_beacon_cap(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            line = next(l for l in s.splitlines() if 'name .. " cap"' in l)
            self.assertIn("Enum.Material.Glass", line, str(p))
            self.assertIn("Transparency = 0.70", line, str(p))
            self.assertNotIn("Enum.Material.Neon", line, str(p))
            self.assertIn("CanCollide = false", line, str(p))
if __name__ == "__main__": unittest.main()
