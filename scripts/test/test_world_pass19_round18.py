"""World pass 19 round 18: DeepGates.travel guards a non-string prompt name."""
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
            body = s[s.index("local function travel(player: Player, promptName: string)"):s.index("function DeepGates.start()")]
            self.assertIn('if type(promptName) ~= "string" then', body, str(p))
            self.assertIn('return', body, str(p))
            self.assertLess(body.index('type(promptName) ~= "string"'), body.index('local route = ROUTES[promptName]'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
