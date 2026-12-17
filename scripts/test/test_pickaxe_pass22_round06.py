"""Pass 22 round 6: MineLife.swingReach refuses a non-finite root position."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function swingReach(player: Player, dir: Vector3?)'):code.index("local function pickaxeInHand(player: Player): boolean")]
        pos = 0
        at = sl.find('if origin.X ~= origin.X', pos)
        self.assertNotEqual(-1, at, 'if origin.X ~= origin.X')
        pos = at + 1
        at = sl.find('math.abs(origin.Z) == math.huge then', pos)
        self.assertNotEqual(-1, at, 'math.abs(origin.Z) == math.huge then')
        pos = at + 1
        at = sl.find('return {}', pos)
        self.assertNotEqual(-1, at, 'return {}')
        pos = at + 1
        at = sl.find('aim = Vector3.new(aim.X, 0, aim.Z)', pos)
        self.assertNotEqual(-1, at, 'aim = Vector3.new(aim.X, 0, aim.Z)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
