"""World pass 15 round 9: Landing.client guards player Instance.

Fresh fault: client read player.Character with no Instance check, so a nil or malformed player errored the client flash wiring instead of returning."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/shared/Landing.luau'
M = ROOT / 'projects/hidden-gems/Shared/Landing.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Landing.client(player)'):]
            self.assertIn('if typeof(player) ~= "Instance" then', block, str(p))
            self.assertIn('return nil, "no player"', block, str(p))
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('player.Character'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
