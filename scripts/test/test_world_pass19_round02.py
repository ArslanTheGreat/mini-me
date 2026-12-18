"""World pass 19 round 2: RusticLook.brazierAt guards inputs and a nil fire part."""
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
            body = s[s.index("local function brazierAt(cf, parent)"):s.index("-- Lanterns along the two places")]
            self.assertIn('if typeof(cf) ~= "CFrame" or typeof(parent) ~= "Instance" then', body, str(p))
            self.assertIn('if typeof(iron) ~= "Instance" then', body, str(p))
            self.assertIn('if not fire then', body, str(p))
            self.assertLess(body.index('if not fire then'), body.index('light.Parent = fire'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
