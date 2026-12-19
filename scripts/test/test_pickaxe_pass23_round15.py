"""Pass 23 round 15: PhysicalMining.pickaxeInHand ignores a disabled or hidden pickaxe."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function pickaxeInHand(player: Player): Tool?'):code.index('local function ladderModule()')]
        pos = 0
        at = sl.find('and child.Enabled ~= false then', pos)
        self.assertNotEqual(-1, at, 'and child.Enabled ~= false then')
        pos = at + 1
        at = sl.find('local visT, visM = handle.Transparency, handle.LocalTransparencyModifier', pos)
        self.assertNotEqual(-1, at, 'local visT, visM = handle.Transparency, handle.LocalTransparencyModifier')
        pos = at + 1
        at = sl.find('visT < 1', pos)
        self.assertNotEqual(-1, at, 'visT < 1')
        pos = at + 1
        at = sl.find('return child', pos)
        self.assertNotEqual(-1, at, 'return child')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
