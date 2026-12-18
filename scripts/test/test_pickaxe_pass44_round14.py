"""Pass 44 round 14: ToolUse.onUse refuses a non-table lastUse player entry.

New in pass 44: lastUse[player] was trusted as a table and indexed by id.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round14Test(unittest.TestCase):
    def test_round_14_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onUse(player, id)"):code.index("local started = false")]
        read = "local mine = lastUse[player]"
        guard = 'if type(mine) ~= "table" then'
        use = "mine[id] = now"
        self.assertIn(read, fn)
        self.assertIn(guard, fn)
        self.assertIn(use, fn)
        self.assertLess(fn.index(read), fn.index(guard))


if __name__ == "__main__":
    unittest.main()
