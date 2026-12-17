"""World pass 6 round 6: BETA VillageCavern must start MoodLight after RusticLook like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_moodlight_start(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local MoodLight = require(script.Parent:WaitForChild(\"MoodLight\"))\n\t\tMoodLight.start()", s, str(p))
            self.assertLess(s.index("RusticLook.start()"), s.index("MoodLight.start()"), str(p))
            self.assertLess(s.index("MoodLight.start()"), s.index("Cavern.lightSeams(holder)"), str(p))
if __name__ == "__main__": unittest.main()
