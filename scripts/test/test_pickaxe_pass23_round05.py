"""Pass 23 round 5: PickaxeHit.powerOf falls back from a non-finite power or requirement."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeHit.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function PickaxeHit.powerOf(value: any): number'):code.index('function PickaxeHit.inRange')]
        pos = 0
        at = sl.find('if n == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if n == math.huge then')
        pos = at + 1
        at = sl.find('return 1', pos)
        self.assertNotEqual(-1, at, 'return 1')
        pos = at + 1
        at = sl.find('return math.floor(n)', pos)
        self.assertNotEqual(-1, at, 'return math.floor(n)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
