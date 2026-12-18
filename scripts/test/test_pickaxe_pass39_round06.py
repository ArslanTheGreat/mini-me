"""Pass 39 round 6: MineLife swing listener refuses a non-number raw Mine_Swings attribute"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass39Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index('swing.OnServerEvent:Connect(function(player, dir)'):code.index('local function startBatBites')]
        self.assertIn('if type(rawSwings) ~= "number" and type(rawSwings) ~= "string" then', fn)
        self.assertIn('rawSwings = nil', fn)
        self.assertNotEqual(-1, fn.find('if type(rawSwings) ~= "number" and type(rawSwings) ~= "string" then'), 'if type(rawSwings) ~= "number" and type(rawSwings) ~= "string" then')
        self.assertNotEqual(-1, fn.find('tonumber(rawSwings)'), 'tonumber(rawSwings)')
        self.assertLess(fn.find('if type(rawSwings) ~= "number" and type(rawSwings) ~= "string" then'), fn.find('tonumber(rawSwings)'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
