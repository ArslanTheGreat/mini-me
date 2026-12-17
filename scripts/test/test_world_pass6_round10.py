"""World pass 6 round 10: BETA Guidance prompts match map distance 9; close-out deep-cave guard kept."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
G_B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
G_M = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
S_B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ServerGuard.luau"
S_M = ROOT / "projects" / "hidden-gems" / "Server" / "ServerGuard.luau"
class T(unittest.TestCase):
    def test_prompt_distance(self):
        for p in (G_B, G_M):
            s = p.read_text(encoding="utf-8")
            self.assertEqual(s.count("prompt.MaxActivationDistance = 9"), 2, str(p))
            self.assertNotIn("MaxActivationDistance = 20", s, str(p))
    def test_deep_cave_limit(self):
        for p in (S_B, S_M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local limit = DEAD_LINE", s, str(p))
            self.assertIn('if workspace:FindFirstChild("HollowRings") or workspace:FindFirstChild("HG_DeepCaverns") or workspace:FindFirstChild("HG_LostMeridian") then', s, str(p))
            self.assertIn("limit = -320", s, str(p))
            self.assertIn("if root.Position.Y < limit then", s, str(p))
if __name__ == "__main__": unittest.main()
