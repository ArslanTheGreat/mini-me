"""World pass 6 round 8: BETA quest post must use spawnX, not mine sx, like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_quest_post_spawn_x(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            line = next(l for l in s.splitlines() if 'part(beacon, "Quest post"' in l)
            self.assertIn("CFrame.new(spawnX, sy + 4, sz - 4)", line, str(p))
            self.assertNotIn("CFrame.new(sx, sy + 4, sz - 4)", line, str(p))
if __name__ == "__main__": unittest.main()
