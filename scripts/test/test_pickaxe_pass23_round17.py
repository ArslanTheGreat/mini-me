"""Pass 23 round 17: PhysicalMining.strike resets an infinite MineStr count to 0."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local hits = seam:GetAttribute("MineStr") or 0'):code.index('local points = 1')]
        pos = 0
        # Map pass 19 round 15 (37c53c6c): floor the MineStr count before the infinity check.
        at = sl.find('hits = math.floor(hits)', pos)
        self.assertNotEqual(-1, at, 'hits = math.floor(hits)')
        pos = at + 1
        at = sl.find('if hits == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if hits == math.huge then')
        pos = at + 1
        at = sl.find('hits = 0', pos)
        self.assertNotEqual(-1, at, 'hits = 0')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
