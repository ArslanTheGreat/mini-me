"""World pass 13 round 13: Claim.claim guards player and plot types.

Fresh fault: Claim.claim read plot.owner and player.UserId straight away, so a nil player or
malformed plot errored the public claim call instead of returning false.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Claim.luau"


class T(unittest.TestCase):
    def test_claim_guards_player_and_plot(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Claim.claim(player: Player, plot)"):s.index("-- ---------------------------------------------------------------- the trickle")]
            guard = 'if not player or typeof(player) ~= "Instance" or type(plot) ~= "table" then\n\t\treturn false\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index("if plot.owner and plot.owner ~= player.UserId then"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
