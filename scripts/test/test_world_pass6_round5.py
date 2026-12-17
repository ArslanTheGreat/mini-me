"""World pass 6 round 5: BETA VillageCavern must start Landing rules like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_landing_start(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local landingHooked = false", s, str(p))
            self.assertIn("if not landingHooked then", s, str(p))
            self.assertIn("landingHooked = true", s, str(p))
            self.assertIn("Landing.start(player)", s, str(p))
            self.assertIn("Players.PlayerAdded:Connect(watchLanding)", s, str(p))
            start = s[s.index("function Cavern.start"):]
            self.assertLess(start.index("Landing.start(player)"), start.index("applyPalette()"), str(p))
if __name__ == "__main__": unittest.main()
