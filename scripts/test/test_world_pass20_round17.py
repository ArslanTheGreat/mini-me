"""World pass 20 round 17: CreatureLife.prepareRig guards a non-Instance model."""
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
            body = s[s.index("local function prepareRig(model)"):s.index("-- One sound per creature")]
            self.assertIn('if typeof(model) ~= "Instance" then', body, str(p))
            self.assertIn('return nil', body, str(p))
            self.assertLess(body.index('typeof(model) ~= "Instance"'), body.index('model:FindFirstChildOfClass("Humanoid")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
