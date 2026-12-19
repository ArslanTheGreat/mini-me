"""Pass 23 round 20: MineLifeClient.startStrike refuses an infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function startStrike(stage: number)'):code.index('startPatternLoop()')]
        pos = 0
        at = sl.find('if hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then')
        pos = at + 1
        at = sl.find('PickaxeClip.patternReset(pattern)', pos)
        self.assertNotEqual(-1, at, 'PickaxeClip.patternReset(pattern)')
        pos = at + 1
        at = sl.find('return', pos)
        self.assertNotEqual(-1, at, 'return')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
