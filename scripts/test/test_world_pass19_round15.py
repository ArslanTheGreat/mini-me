"""World pass 19 round 15: CreatureLife.belongsToPlayer guards a non-Instance model."""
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
            body = s[s.index("local function belongsToPlayer(model): boolean"):s.index("-- A jointed rig cannot be moved")]
            self.assertIn('if typeof(model) ~= "Instance" then', body, str(p))
            self.assertIn('return false', body, str(p))
            self.assertLess(body.index('typeof(model) ~= "Instance"'), body.index('Players:GetPlayerFromCharacter(model)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
