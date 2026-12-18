"""World pass 15 round 10: Landing.countDeath guards player Instance.

Fresh fault: countDeath called profile(player) and player:SetAttribute with no Instance check, so a nil or malformed player errored the death count instead of returning 0."""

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
            block = s[s.index('function Landing.countDeath(player)'):s.index('-- On the server: health at zero')]
            self.assertIn('if typeof(player) ~= "Instance" then\n\t\treturn 0\n\tend', block, str(p))
            self.assertLess(block.index('typeof(player) ~= "Instance"'), block.index('profile(player)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
