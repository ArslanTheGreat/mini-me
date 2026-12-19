"""Pass 23 round 10: MiningService.onPrompt rejects an infinite saved pick before the tier gate."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local pick = tonumber(profile.pick) or 1'):code.index('profile = { pick = pick }')]
        pos = 0
        at = sl.find('if pick == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if pick == math.huge then')
        pos = at + 1
        at = sl.find('pick = 1', pos)
        self.assertNotEqual(-1, at, 'pick = 1')
        pos = at + 1
        at = sl.find('pick = math.floor(pick)', pos)
        self.assertNotEqual(-1, at, 'pick = math.floor(pick)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
