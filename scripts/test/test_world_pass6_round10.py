"""World pass 6 round 10: BETA ServerGuard must use the map deep-cave dead line on deep maps."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ServerGuard.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "ServerGuard.luau"
class T(unittest.TestCase):
    def test_deep_cave_limit(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local limit = DEAD_LINE", s, str(p))
            self.assertIn('if workspace:FindFirstChild("HollowRings") or workspace:FindFirstChild("HG_DeepCaverns") or workspace:FindFirstChild("HG_LostMeridian") then', s, str(p))
            self.assertIn("limit = -320", s, str(p))
            self.assertIn("if root.Position.Y < limit then", s, str(p))
if __name__ == "__main__": unittest.main()
