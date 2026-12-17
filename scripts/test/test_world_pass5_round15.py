"""World pass 5 round 15: BETA Guidance dark tier must only count while the dark_tier step is accepted like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
class T(unittest.TestCase):
    def test_dark_tier_accept_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local step = STEPS[s.step]\n\t\t\tif step and step.key == \"dark_tier\" and s.accepted and s.dark < 1 then", s, str(p))
            self.assertNotIn("if s.dark < 1 then\n\t\t\t\ts.dark = 1\n\t\t\t\tprint(\"[Guide] \" .. player.Name .. \" reached the dark basalt tier\")", s, str(p))
if __name__ == "__main__": unittest.main()
