"""World pass 15 round 2: Claim.claim guards a missing claimPrompt field.

Fresh fault: claim set plot.claimPrompt.Enabled = false directly, so a plot table without a claim prompt errored the public claim call after the owner check."""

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
            block = s[s.index('function Claim.claim(player: Player, plot)'):s.index('-- ---------------------------------------------------------------- the trickle and the hoist')]
            self.assertIn('\tif plot.claimPrompt then\n\t\tplot.claimPrompt.Enabled = false\n\tend', block, str(p))
            self.assertNotIn('\n\tplot.claimPrompt.Enabled = false\n', block, str(p))
            self.assertLess(block.index('if plot.claimPrompt then'), block.index('plot.claimPrompt.Enabled = false'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
