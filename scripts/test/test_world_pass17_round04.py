"""World pass 17 round 4: CreatureLife.nearestPlayer checks position and a BasePart root."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/CreatureLife.luau'
M = ROOT / 'projects/hidden-gems/Server/CreatureLife.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function nearestPlayer(position)"):s.index("-- A waypoint a short walk from home")]
            self.assertIn('if typeof(position) ~= "Vector3" then', body, str(p))
            self.assertIn('return nil, math.huge', body, str(p))
            self.assertIn('if root and root:IsA("BasePart") then', body, str(p))
            self.assertIn('local p = root.Position', body, str(p))
            self.assertIn('if p.X == p.X and p.Y == p.Y and p.Z == p.Z', body, str(p))
            self.assertLess(body.index('typeof(position) ~= "Vector3"'), body.index("for _, player in ipairs(Players:GetPlayers())"), str(p))
            self.assertNotIn('if root then\n\t\t\tlocal distance = (root.Position - position).Magnitude', body, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
