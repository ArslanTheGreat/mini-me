"""Pass 18 round 16: PhysicalMining.strike fixes a non-finite Mine_HitWall wall clock."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round16Test(unittest.TestCase):
    def test_strike_sanitizes_non_finite_hit_wall(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        strike = code[code.index("function PhysicalMining.strike(player: Player, dir: Vector3?)"):code.index("function PhysicalMining.start")]
        wall = 'player:SetAttribute("Mine_HitWall", workspace:GetServerTimeNow())'
        read = 'local hitWall = player:GetAttribute("Mine_HitWall")'
        guard = 'if type(hitWall) ~= "number" or hitWall ~= hitWall or math.abs(hitWall) == math.huge then'
        fallback = 'player:SetAttribute("Mine_HitWall", os.clock())'
        self.assertEqual(2, strike.count(wall))
        self.assertEqual(2, strike.count(read))
        self.assertEqual(2, strike.count(guard))
        self.assertEqual(2, strike.count(fallback))
        first = strike.index(wall)
        self.assertLess(first, strike.index(read))
        second = strike.index(wall, first + 1)
        self.assertLess(second, strike.index(read, strike.index(read) + 1))


if __name__ == "__main__":
    unittest.main()
