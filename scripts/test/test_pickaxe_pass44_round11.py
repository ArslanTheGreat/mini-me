"""Pass 44 round 11: ToolInput.isToolId refuses a non-table TOOLS list.

New in pass 44: isToolId walked the TOOLS table with ipairs and errored when TOOLS
was replaced by a non-table value.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round11Test(unittest.TestCase):
    def test_round_11_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/ToolInput.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function isToolId(id: string): boolean"):code.index("local function equippedTool")]
        guard = 'if type(TOOLS) ~= "table" then'
        loop = "for _, name in ipairs(TOOLS) do"
        self.assertIn(guard, fn)
        self.assertIn(loop, fn)
        self.assertLess(fn.index(guard), fn.index(loop))


if __name__ == "__main__":
    unittest.main()
