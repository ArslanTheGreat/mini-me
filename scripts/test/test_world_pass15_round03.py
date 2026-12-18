"""World pass 15 round 3: Claim.bestGirl guards collection and GIRLS tables.

Fresh fault: bestGirl wrapped DeepWell.state in pcall but then iterated DeepWell.GIRLS and indexed state.collection raw, so a missing collection or girls list errored the shelf refresh."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/Claim.luau'
M = ROOT / 'projects/hidden-gems/Server/Claim.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function bestGirl(player: Player)'):s.index('local function clearShelf(plot)')]
            self.assertIn('if type(state) ~= "table" or type(state.collection) ~= "table" or type(DeepWell.GIRLS) ~= "table" then', block, str(p))
            self.assertIn('if type(girl) == "table" and (state.collection[girl.id] or 0) > 0 then', block, str(p))
            self.assertLess(block.index('type(state.collection) ~= "table"'), block.index('ipairs(DeepWell.GIRLS)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
