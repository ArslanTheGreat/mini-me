"""Pass 44 round 15: MiningService.nodeState refuses a non-table stored state.

New in pass 44: nodeState returned a truthy non-table state entry and indexed it.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function nodeState(model)"):code.index("local function rememberLook")]
        read = "local s = state[model]"
        guard = 'if type(s) ~= "table" then'
        reset = "if not s then"
        self.assertIn(read, fn)
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))


if __name__ == "__main__":
    unittest.main()
