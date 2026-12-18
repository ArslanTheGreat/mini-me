"""Pass 23 round 19: MineLifeClient.reachNow rejects a non-finite Reach."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function reachNow(): number'):code.index('local Seams = require')]
        pos = 0
        at = sl.find('if type(r) == "number" and r == r and r > 0 and math.abs(r) ~= math.huge then', pos)
        self.assertNotEqual(-1, at, 'if type(r) == "number" and r == r and r > 0 and math.abs(r) ~= math.huge then')
        pos = at + 1
        at = sl.find('return r', pos)
        self.assertNotEqual(-1, at, 'return r')
        pos = at + 1
        at = sl.find('return 13', pos)
        self.assertNotEqual(-1, at, 'return 13')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
