"""Pass 23 round 3: Pickaxe.tierFor rejects an infinite pick level."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function Pickaxe.tierFor(pick)'):code.index('function Pickaxe.cooldown(tier)')]
        pos = 0
        at = sl.find('if n == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if n == math.huge then')
        pos = at + 1
        at = sl.find('return nil', pos)
        self.assertNotEqual(-1, at, 'return nil')
        pos = at + 1
        at = sl.find('return PickaxeTiers.forPick(n).key', pos)
        self.assertNotEqual(-1, at, 'return PickaxeTiers.forPick(n).key')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
