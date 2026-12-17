"""Pass 22 round 11: PhysicalMining.report sanitizes a non-finite Stage attribute."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function PhysicalMining.report(seam: Model?)'):code.index('return "hits by tier: "')]
        pos = 0
        at = sl.find('local stage = tonumber(seam:GetAttribute("Stage")) or 0', pos)
        self.assertNotEqual(-1, at, 'local stage = tonumber(seam:GetAttribute("Stage")) or 0')
        pos = at + 1
        at = sl.find('if stage ~= stage or math.abs(stage) == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if stage ~= stage or math.abs(stage) == math.huge then')
        pos = at + 1
        at = sl.find('stage = 0', pos)
        self.assertNotEqual(-1, at, 'stage = 0')
        pos = at + 1
        at = sl.find('STAGES[stage + 1]', pos)
        self.assertNotEqual(-1, at, 'STAGES[stage + 1]')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
