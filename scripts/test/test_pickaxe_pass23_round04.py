"""Pass 23 round 4: PickaxeTiers.forPick falls back from a non-finite pick level."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeTiers.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function PickaxeTiers.forPick(pick): any'):code.index('function PickaxeTiers.byKey(key): any')]
        pos = 0
        at = sl.find('if n ~= n or math.abs(n) == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if n ~= n or math.abs(n) == math.huge then')
        pos = at + 1
        at = sl.find('n = 1', pos)
        self.assertNotEqual(-1, at, 'n = 1')
        pos = at + 1
        at = sl.find('local best = PickaxeTiers.tiers[1]', pos)
        self.assertNotEqual(-1, at, 'local best = PickaxeTiers.tiers[1]')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
