"""Pass 22 round 16: MineLifeClient.popFlash rejects a non-finite rank colour."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function popFlash(at, rank)'):code.index('nextCore = nextCore % #made.slots + 1')]
        pos = 0
        at = sl.find('if typeof(rank) ~= "Color3" then', pos)
        self.assertNotEqual(-1, at, 'if typeof(rank) ~= "Color3" then')
        pos = at + 1
        at = sl.find('if rank.R ~= rank.R or rank.G ~= rank.G or rank.B ~= rank.B', pos)
        self.assertNotEqual(-1, at, 'if rank.R ~= rank.R or rank.G ~= rank.G or rank.B ~= rank.B')
        pos = at + 1
        at = sl.find('math.abs(rank.B) == math.huge then', pos)
        self.assertNotEqual(-1, at, 'math.abs(rank.B) == math.huge then')
        pos = at + 1
        at = sl.find('local made = ensureCorePool()', pos)
        self.assertNotEqual(-1, at, 'local made = ensureCorePool()')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
