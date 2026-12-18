"""Pass 23 round 16: PhysicalMining.strike resets an infinite Hits count to 4."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local needed = seam:GetAttribute("Hits") or 4'):code.index('local hits = seam:GetAttribute("MineStr") or 0')]
        pos = 0
        # Map pass 19 round 14 (37c53c6c): floor the Hits count before the infinity check.
        at = sl.find('needed = math.floor(needed)', pos)
        self.assertNotEqual(-1, at, 'needed = math.floor(needed)')
        pos = at + 1
        at = sl.find('if needed == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if needed == math.huge then')
        pos = at + 1
        at = sl.find('needed = 4', pos)
        self.assertNotEqual(-1, at, 'needed = 4')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
