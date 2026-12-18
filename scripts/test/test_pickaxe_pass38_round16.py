"""Pass 38 round 16: OreNodes.dress refuses a non-number pick requirement from Config"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass38Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function OreNodes.dress'):code.index('function OreNodes.start')]
        self.assertIn('if type(need) ~= "number" and type(need) ~= "string" then', fn)
        self.assertIn('need = nil', fn)
        self.assertNotEqual(-1, fn.find('if type(need) ~= "number" and type(need) ~= "string" then'), 'if type(need) ~= "number" and type(need) ~= "string" then')
        self.assertNotEqual(-1, fn.find('tonumber(need)'), 'tonumber(need)')
        self.assertLess(fn.find('if type(need) ~= "number" and type(need) ~= "string" then'), fn.find('tonumber(need)'), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
