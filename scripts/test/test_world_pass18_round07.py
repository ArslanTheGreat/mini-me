"""World pass 18 round 7: RusticLook.stair guards its inputs and a nil step."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticLook.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticLook.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function stair(fromCf, steps, rise, run, parent)"):s.index("local function ropeBridge(cf, length, parent)")]
            self.assertIn('if typeof(fromCf) ~= "CFrame" or type(steps) ~= "number" or steps ~= steps or math.abs(steps) == math.huge or type(rise) ~= "number" or rise ~= rise or math.abs(rise) == math.huge or type(run) ~= "number" or run ~= run or math.abs(run) == math.huge or typeof(parent) ~= "Instance" then', body, str(p))
            self.assertIn('if step then', body, str(p))
            self.assertLess(body.index('typeof(fromCf) ~= "CFrame"'), body.index('local made = 0'), str(p))
            self.assertLess(body.index('if step then'), body.index('step.CanCollide = true'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
