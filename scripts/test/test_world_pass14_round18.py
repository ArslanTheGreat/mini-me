"""Landing.start guards player Instance.

Fresh fault: start indexed player.Character and watched[player] with no Instance check, so a nil or malformed player errored the landing watch.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/shared/Landing.luau'
M = ROOT / 'projects/hidden-gems/Shared/Landing.luau'


class T(unittest.TestCase):
    def test_start_guards_player_instance(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Landing.start(player)'):s.index('-- On the client: health changed')]
            self.assertIn('\tif typeof(player) ~= "Instance" then\n\t\treturn nil, "no player"\n\tend', block, str(p))
            self.assertLess(block.index('if not Landing.CFG.on then'), block.index('if typeof(player) ~= "Instance" then'), str(p))
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('if watched[player] then'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
