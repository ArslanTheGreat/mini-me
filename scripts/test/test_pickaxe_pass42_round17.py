"""Pass 42 round 17: ToolUse.known refuses a non-table Tools.IDS"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function known(id)'):code.index('local useTokens = {}')]
        guards = ['if type(Tools.IDS) ~= "table" then', 'return false', 'ipairs(Tools.IDS)']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('if type(Tools.IDS) ~= "table" then', 'return false'), ('return false', 'ipairs(Tools.IDS)')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
