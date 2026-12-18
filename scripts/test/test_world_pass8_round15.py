"""World pass 8 round 15: UltimateCinema must require a BasePart root and a finite positive Health before playing."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateCinema.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "UltimateCinema.luau"


class T(unittest.TestCase):
    def test_root_and_health_are_guarded_before_play(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Cinema.play("):s.index("local camera = workspace.CurrentCamera")]
            self.assertIn('if not root or not root:IsA("BasePart") or not humanoid then', block, str(p))
            self.assertIn("local health = humanoid.Health", block, str(p))
            self.assertIn('if type(health) ~= "number" or health ~= health or health == math.huge or health == -math.huge or health <= 0 then', block, str(p))
            self.assertNotIn("humanoid.Health <= 0", block, str(p))
            self.assertLess(block.index('if not root or not root:IsA("BasePart")'), block.index("local health"), str(p))
            self.assertLess(s.index("local health"), s.index("root.Position", s.index("local health")), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
