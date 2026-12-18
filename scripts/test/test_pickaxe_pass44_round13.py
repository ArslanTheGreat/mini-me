"""Pass 44 round 13: ToolUse.setFor refuses a non-table useTokens player entry.

New in pass 44: pass 42 round 18 guarded a non-Instance player; setFor still
indexed a non-table stored token map.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round13Test(unittest.TestCase):
    def test_round_13_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function setFor(player, name, seconds)"):code.index("local JOBS = {")]
        read = "local byName = useTokens[player]"
        guard = 'if type(byName) ~= "table" then'
        self.assertIn(read, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(read), fn.index(guard))


if __name__ == "__main__":
    unittest.main()
