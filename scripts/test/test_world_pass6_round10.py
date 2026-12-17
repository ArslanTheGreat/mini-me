"""World pass 6 round 10: BETA Guidance quest prompts must use distance 9, not 20, like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
class T(unittest.TestCase):
    def test_prompt_distance(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertEqual(s.count("prompt.MaxActivationDistance = 9"), 2, str(p))
            self.assertNotIn("MaxActivationDistance = 20", s, str(p))
if __name__ == "__main__": unittest.main()
