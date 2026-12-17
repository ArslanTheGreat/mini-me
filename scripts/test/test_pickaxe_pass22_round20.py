"""Pass 22 round 20: MineLife.hitCreature skips the shove on a non-finite pivot or base position."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local rootedUntil = tonumber(c.model:GetAttribute("HG_RootUntil")) or 0'):code.index('if c.hp <= 0 then')]
        pos = 0
        at = sl.find('local shoveFinite = pivotPosition.X == pivotPosition.X', pos)
        self.assertNotEqual(-1, at, 'local shoveFinite = pivotPosition.X == pivotPosition.X')
        pos = at + 1
        at = sl.find('math.abs(basePosition.Z) ~= math.huge', pos)
        self.assertNotEqual(-1, at, 'math.abs(basePosition.Z) ~= math.huge')
        pos = at + 1
        at = sl.find('if shoveFinite then', pos)
        self.assertNotEqual(-1, at, 'if shoveFinite then')
        pos = at + 1
        at = sl.find('local away = pivot.Position - c.base.Position', pos)
        self.assertNotEqual(-1, at, 'local away = pivot.Position - c.base.Position')
        pos = at + 1
        at = sl.find('away = away.Unit', pos)
        self.assertNotEqual(-1, at, 'away = away.Unit')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
