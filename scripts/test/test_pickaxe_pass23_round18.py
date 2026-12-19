"""Pass 23 round 18: PhysicalMining.strike resets an infinite Pick requirement to 1."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local need = tonumber(seam:GetAttribute("Pick")) or 1'):code.index('local tierPick = math.max(1, math.floor(pick))')]
        pos = 0
        at = sl.find('if need == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if need == math.huge then')
        pos = at + 1
        at = sl.find('need = 1', pos)
        self.assertNotEqual(-1, at, 'need = 1')
        pos = at + 1
        at = sl.find('need = math.max(1, math.floor(need))', pos)
        self.assertNotEqual(-1, at, 'need = math.max(1, math.floor(need))')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
