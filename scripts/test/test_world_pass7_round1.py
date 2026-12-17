"""World pass 7 round 1: BETA VillageCavern boot must start MoodLight after RusticLook."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"

class T(unittest.TestCase):
    def test_moodlight_boots_after_look_in_beta_and_map(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('require(script.Parent:WaitForChild("MoodLight"))', s, str(p))
            self.assertIn("MoodLight.start()", s, str(p))
            if p == B:
                self.assertLess(s.index("RusticLook.start()"), s.index("MoodLight.start()"),
                                "BETA MoodLight must scan the finished town after the look pass")
                self.assertIn('d.Name == "Cut face"', s)

if __name__ == "__main__":
    unittest.main()
