"""Pass 40 round 15: ToolOwn.pickaxeCurrent refuses a non-Instance player.

New in pass 40: pass 28 round 20 guarded wantedIds' player; pickaxeCurrent still called GetAttribute on a non-Instance player.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function pickaxeCurrent(player, id, tool)'):code.index('local function wantedIds')]
        self.assertIn('if typeof(player) ~= "Instance" then', fn)
        self.assertIn('return false', fn)
        self.assertIn('tool.Name:find("_retired_")', fn)
        self.assertLess(fn.index('if typeof(player) ~= "Instance" then'), fn.index('return false'))
        self.assertLess(fn.index('return false'), fn.index('tool.Name:find("_retired_")'))


if __name__ == "__main__":
    unittest.main()
