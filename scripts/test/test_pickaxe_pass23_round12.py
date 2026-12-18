"""Pass 23 round 12: MineLife.playerHit refuses a non-finite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function MineLife.playerHit(player: Player, model: Model, amount: number?)'):code.index('for i, c in ipairs(alive) do')]
        pos = 0
        at = sl.find('if ch and hum and type(hum.Health) == "number" and (not (hum.Health > 0) or math.abs(hum.Health) == math.huge) then', pos)
        self.assertNotEqual(-1, at, 'if ch and hum and type(hum.Health) == "number" and (not (hum.Health > 0) or math.abs(hum.Health) == math.huge) then')
        pos = at + 1
        at = sl.find('return false, "dead player"', pos)
        self.assertNotEqual(-1, at, 'return false, "dead player"')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
