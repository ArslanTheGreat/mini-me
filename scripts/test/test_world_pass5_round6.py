"""World pass 5 round 6: BETA quest marker and post must be muted like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_quest_marker_and_post(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            marker = next(l for l in s.splitlines() if 'part(beacon, "Quest marker"' in l)
            post = next(l for l in s.splitlines() if 'part(beacon, "Quest post"' in l)
            self.assertIn("Color3.fromRGB(160, 152, 136)", marker, str(p))
            self.assertIn("Color3.fromRGB(180, 140, 84)", post, str(p))
            self.assertNotIn("Color3.fromRGB(250, 244, 230)", s, str(p))
            self.assertNotIn("Color3.fromRGB(228, 178, 106)", s, str(p))
if __name__ == "__main__": unittest.main()
