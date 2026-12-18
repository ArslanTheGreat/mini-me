"""World pass 15 round 4: Claim.bestGem requires profile.cores to be a table.

Fresh fault: bestGem rejected only a missing or false cores field, so a string or number cores value reached ipairs and errored the shelf refresh."""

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
            block = s[s.index('local function bestGem(player: Player)'):s.index('local function bestGirl(player: Player)')]
            self.assertIn('if type(profile) ~= "table" or type(profile.cores) ~= "table" then', block, str(p))
            self.assertNotIn('if not profile or not profile.cores then', block, str(p))
            self.assertLess(block.index('type(profile.cores) ~= "table"'), block.index('ipairs(profile.cores)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
