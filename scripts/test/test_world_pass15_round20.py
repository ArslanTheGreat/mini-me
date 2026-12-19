"""World pass 15 round 20: HudClient.pop ignores a non-Instance button.

Fresh fault: pop called button:FindFirstChildOfClass with no Instance check, so a malformed or destroyed button entry errored the press pop."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/HudClient.luau'
M = ROOT / 'projects/hidden-gems/Client/HudClient.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function pop(button)'):s.index('local function wirePops()')]
            self.assertIn('if typeof(button) ~= "Instance" then\n\t\treturn\n\tend', block, str(p))
            self.assertLess(block.index('typeof(button) ~= "Instance"'), block.index('FindFirstChildOfClass("UIStroke")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
