"""Map audit pass 36 round 5: Claim.collect rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Claim.luau"
M = ROOT / "projects/hidden-gems/Server/Claim.luau"


class MapPass36Round5(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('function Claim.collect(')
            block = s[a:s.index('local amount = math.floor(plot.pending)', a) + len('local amount = math.floor(plot.pending)')]
            guard = 'if typeof(player) == "Instance" and not player:IsA("Player") then\n\t\treturn false\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('if not plot.owner or plot.owner ~= player.UserId then'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
