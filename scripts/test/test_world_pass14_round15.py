"""Claim.collect guards player and plot types.

Fresh fault: collect read plot.owner and player.UserId straight away, so a nil player or malformed plot errored the public collect call.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/Claim.luau'
M = ROOT / 'projects/hidden-gems/Server/Claim.luau'


class T(unittest.TestCase):
    def test_collect_guards_player_and_plot(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Claim.collect('):s.index('-- Test hook: pretend')]
            self.assertIn('\tif typeof(player) ~= "Instance" or type(plot) ~= "table" then\n\t\treturn false\n\tend\n\tif not plot.owner or plot.owner ~= player.UserId then', block, str(p))
            self.assertLess(block.index('if typeof(player) ~= "Instance" or type(plot) ~= "table" then'), block.index('if not plot.owner or plot.owner ~= player.UserId then'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
