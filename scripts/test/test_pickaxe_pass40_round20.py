"""Pass 40 round 20: ToolUse.onUse refuses a non-Instance player.

New in pass 40: pass 39 round 12 guarded onUse's character; onUse still read player.Name on a non-Instance player before any guard.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function onUse(player, id)'):code.index('local started = false')]
        self.assertIn('if typeof(player) ~= "Instance" then', fn)
        self.assertIn('return', fn)
        self.assertIn('if type(id) ~= "string" or not known(id) then', fn)
        self.assertLess(fn.index('if typeof(player) ~= "Instance" then'), fn.index('return'))
        self.assertLess(fn.index('return'), fn.index('if type(id) ~= "string" or not known(id) then'))


if __name__ == "__main__":
    unittest.main()
