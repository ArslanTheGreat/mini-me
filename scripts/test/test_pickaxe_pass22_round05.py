"""Pass 22 round 5: MineLife.hurt refuses a non-finite root position or hit origin."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function hurt(player: Player, amount: number, from: Vector3)'):code.index('if push.Magnitude < 0.1 then')]
        pos = 0
        at = sl.find('local origin = root.Position', pos)
        self.assertNotEqual(-1, at, 'local origin = root.Position')
        pos = at + 1
        at = sl.find('if origin.X ~= origin.X', pos)
        self.assertNotEqual(-1, at, 'if origin.X ~= origin.X')
        pos = at + 1
        at = sl.find('if typeof(from) ~= "Vector3" then return end', pos)
        self.assertNotEqual(-1, at, 'if typeof(from) ~= "Vector3" then return end')
        pos = at + 1
        at = sl.find('if from.X ~= from.X', pos)
        self.assertNotEqual(-1, at, 'if from.X ~= from.X')
        pos = at + 1
        at = sl.find('local push = (origin - from)', pos)
        self.assertNotEqual(-1, at, 'local push = (origin - from)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
