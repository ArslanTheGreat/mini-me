"""Pass 22 round 7: MineLife.pickaxeInHand ignores a disabled or hidden pickaxe."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function pickaxeInHand(player: Player): boolean'):code.index('local function swingGap(player: Player): number')]
        pos = 0
        at = sl.find('child.Enabled ~= false', pos)
        self.assertNotEqual(-1, at, 'child.Enabled ~= false')
        pos = at + 1
        at = sl.find('local visT, visM = handle.Transparency, handle.LocalTransparencyModifier', pos)
        self.assertNotEqual(-1, at, 'local visT, visM = handle.Transparency, handle.LocalTransparencyModifier')
        pos = at + 1
        at = sl.find('visT < 1', pos)
        self.assertNotEqual(-1, at, 'visT < 1')
        pos = at + 1
        at = sl.find('return true', pos)
        self.assertNotEqual(-1, at, 'return true')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
