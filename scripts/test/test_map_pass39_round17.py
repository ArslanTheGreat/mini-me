"""Map audit pass 39 round 17: watchArrival rejects non-Player Instance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
M = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"


class MapPass39Round17(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function watchArrival(player: Player, layout)'):s.index('local function refusalOf', s.index('local function watchArrival(player: Player, layout)'))]
            self.assertIn('if not player:IsA("Player") then\n\t\treturn\n\tend', block, str(p))
            self.assertLess(block.index('if not player:IsA("Player") then\n\t\treturn\n\tend'), block.index('local from, doorKey = joinSource(player)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
