"""World pass 8 round 2: UltimateBar tap and key must not request another ultimate while the cinema plays."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateBar.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "UltimateBar.luau"


class T(unittest.TestCase):
    def test_fire_refuses_while_cinema_plays(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            fire = s[s.index("local function fire()"):s.index("press.Activated:Connect(fire)")]
            self.assertIn("if Cinema.playing() then\n\t\treturn\n\tend", fire, str(p))
            self.assertLess(fire.index("if Cinema.playing() then"),
                            fire.index('ReplicatedStorage:FindFirstChild("HG_UltimateFire")'), str(p))
            self.assertIn("press.Activated:Connect(fire)", s, str(p))
            self.assertIn("if input.KeyCode == Enum.KeyCode.V and not Cinema.playing() then", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
