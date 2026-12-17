"""Pass 22 round 8: MineLife.loopCritter sanitizes a non-finite HG_RootSlowUntil."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local slowUntil = tonumber(creature.model:GetAttribute("HG_RootSlowUntil")) or 0'):code.index('travelled = (travelled + runSpeed / 30) % total')]
        pos = 0
        at = sl.find('if not slowUntil or slowUntil ~= slowUntil or math.abs(slowUntil) == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if not slowUntil or slowUntil ~= slowUntil or math.abs(slowUntil) == math.huge then')
        pos = at + 1
        at = sl.find('slowUntil = 0', pos)
        self.assertNotEqual(-1, at, 'slowUntil = 0')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
