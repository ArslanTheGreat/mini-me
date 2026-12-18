"""Map audit pass 39 round 11: Claim.claim rejects bad plot index."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Claim.luau"
M = ROOT / "projects/hidden-gems/Server/Claim.luau"


class MapPass39Round11(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Claim.claim(player: Player, plot)'):s.index('local function payTrickle(plot)', s.index('function Claim.claim(player: Player, plot)'))]
            self.assertIn('if type(plot.index) ~= "number" or plot.index ~= plot.index or math.abs(plot.index) == math.huge then\n\t\treturn false\n\tend', block, str(p))
            self.assertLess(block.index('if type(plot.index) ~= "number" or plot.index ~= plot.index or math.abs(plot.index) == math.huge then\n\t\treturn false\n\tend'), block.index('if plot.owner and plot.owner ~= player.UserId then'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
