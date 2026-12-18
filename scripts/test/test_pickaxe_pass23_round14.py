"""Pass 23 round 14: MineLife.loopCritter refuses an infinite HG_RootUntil."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local rootUntil = tonumber(creature.model:GetAttribute("HG_RootUntil")) or 0'):code.index('if now < rootUntil then')]
        pos = 0
        at = sl.find('if not rootUntil or rootUntil ~= rootUntil or math.abs(rootUntil) == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if not rootUntil or rootUntil ~= rootUntil or math.abs(rootUntil) == math.huge then')
        pos = at + 1
        at = sl.find('rootUntil = 0', pos)
        self.assertNotEqual(-1, at, 'rootUntil = 0')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
