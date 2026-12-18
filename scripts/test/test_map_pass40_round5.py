"""Map audit pass 40 round 5: Claim.onPlayerAdded rejects a non-Player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Claim.luau"
M = ROOT / "projects/hidden-gems/Server/Claim.luau"


class MapPass40Round5(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function onPlayerAdded(player)'):s.index('function Claim.start()', s.index('local function onPlayerAdded(player)'))]
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn\n\tend', block, str(p))
            self.assertLess(block.index('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn\n\tend'), block.index('if not byPlayer[player] then'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
