"""World pass 22 round 17: TravelDoors.watchArrival requires a real Player before CharacterAdded."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/TravelDoors.luau'
M = ROOT / 'projects/hidden-gems/Server/TravelDoors.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index("local function watchArrival(")
            body = s[a:s.index("-- ---------------------------------------------------------------- the jump", a)]
            self.assertIn('if not player:IsA("Player") then', body, str(p))
            self.assertLess(body.index('if not player:IsA("Player") then'), body.index("player.CharacterAdded:Connect(arrived)"), str(p))
            self.assertLess(body.index('if not player:IsA("Player") then'), body.index("local from, doorKey = joinSource(player)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
