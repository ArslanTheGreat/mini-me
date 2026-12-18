"""World pass 15 round 14: TravelDoorsClient.selectPrompt ignores a non-Instance prompt.

Fresh fault: selectPrompt stored any value as selectedPrompt and refreshPrompt read Parent and Enabled straight away, so a malformed prompt errored the prompt selection."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/TravelDoorsClient.luau'
M = ROOT / 'projects/hidden-gems/Client/TravelDoorsClient.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function selectPrompt(prompt)'):s.index('local function layout()')]
            self.assertIn('if prompt ~= nil and typeof(prompt) ~= "Instance" then', block, str(p))
            self.assertIn('prompt = nil', block, str(p))
            self.assertLess(block.index('typeof(prompt) ~= "Instance"'), block.index('selectedPrompt = prompt'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
