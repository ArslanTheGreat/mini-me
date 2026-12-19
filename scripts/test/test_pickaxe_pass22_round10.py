"""Pass 22 round 10: PhysicalMining.strike refuses a non-number or infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function PhysicalMining.strike(player: Player, dir: Vector3?)'):code.index('local bodyChar = player.Character')]
        pos = 0
        at = sl.find('local strikeHealth = tonumber(bodyHum.Health)', pos)
        self.assertNotEqual(-1, at, 'local strikeHealth = tonumber(bodyHum.Health)')
        pos = at + 1
        at = sl.find('if not strikeHealth or strikeHealth ~= strikeHealth or math.abs(strikeHealth) == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if not strikeHealth or strikeHealth ~= strikeHealth or math.abs(strikeHealth) == math.huge then')
        pos = at + 1
        at = sl.find('return refuse(player, "a dead hand cannot cut a seam")', pos)
        self.assertNotEqual(-1, at, 'return refuse(player, "a dead hand cannot cut a seam")')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
