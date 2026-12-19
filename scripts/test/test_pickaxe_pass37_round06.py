"""Pass 37 round 6: ToolOwn.retiredFolder replaces a non-Folder HG_ToolRetired child.

New in pass 37: ToolOwn.retiredFolder had no earlier pass; a same-named non-Folder child was returned and received retired tools.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round06Test(unittest.TestCase):
    def test_round_06_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function retiredFolder"):code.index("local function toolName")]
        guard = 'if folder and not folder:IsA("Folder") then'
        reset = "folder:Destroy()"
        read = "if not folder then"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
