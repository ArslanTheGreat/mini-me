"""Pass 23 round 6: PickaxeClip.normalizeStage rejects an infinite stage."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function normalizeStage(stage): number'):code.index('function PickaxeClip.strike(stage: number)')]
        pos = 0
        at = sl.find('if n == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if n == math.huge then')
        pos = at + 1
        at = sl.find('n = 1', pos)
        self.assertNotEqual(-1, at, 'n = 1')
        pos = at + 1
        at = sl.find('return math.clamp(math.floor(n), 1, #PickaxeClip.STRIKES)', pos)
        self.assertNotEqual(-1, at, 'return math.clamp(math.floor(n), 1, #PickaxeClip.STRIKES)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
