"""World pass 18 round 6: RusticLook.ropeBridge guards its inputs and a nil deck."""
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
            body = s[s.index("local function ropeBridge(cf, length, parent)"):s.index("function Look.heights()")]
            self.assertIn('if typeof(cf) ~= "CFrame" or type(length) ~= "number" or length ~= length or math.abs(length) == math.huge or typeof(parent) ~= "Instance" then', body, str(p))
            self.assertIn('if not bdeck then', body, str(p))
            self.assertLess(body.index('typeof(cf) ~= "CFrame"'), body.index('local bridge = folder('), str(p))
            self.assertLess(body.index('if not bdeck then'), body.index('bdeck.CanCollide = true'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
