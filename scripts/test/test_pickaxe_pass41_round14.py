"""Pass 41 round 14: ToolInput.ready non-string id returns false"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/ToolInput.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function ready(id: string, tool: Tool): boolean'):code.index('local syncHook')]
        for s in ['if type(id) ~= "string" then', 'return false', 'lastUse[id]']:
            self.assertIn(s, fn)
        self.assertLess(fn.index('if type(id) ~= "string" then'), fn.index('lastUse[id]'), "guard must come before the read")
        self.assertLess(fn.index('return false'), fn.index('lastUse[id]'))

if __name__ == "__main__":
    unittest.main()
