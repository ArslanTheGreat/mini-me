"""World pass 18 round 19: DeepGates.saveToast guards player and text."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/DeepGates.luau'
M = ROOT / 'projects/hidden-gems/Server/DeepGates.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function saveToast(player: Player, text: string)"):s.index("local function refreshZone()")]
            self.assertIn('if typeof(player) ~= "Instance" or type(text) ~= "string" then', body, str(p))
            self.assertIn('return', body, str(p))
            self.assertLess(body.index('typeof(player) ~= "Instance"'), body.index("local ok, Save = pcall"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
