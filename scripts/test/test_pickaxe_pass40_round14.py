"""Pass 40 round 14: ToolOwn.toolName refuses a non-Instance player.

New in pass 40: pass 37 round 6 guarded retiredFolder and pass 39 round 13 guarded equipped's id; toolName still called GetAttribute on a non-Instance player.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round14Test(unittest.TestCase):
    def test_round_14_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function toolName(id, player)'):code.index('local function pickaxeRecord')]
        self.assertIn('if typeof(player) ~= "Instance" then', fn)
        self.assertIn('player = nil', fn)
        self.assertIn('player and player:GetAttribute("BETA_Pick")', fn)
        self.assertLess(fn.index('if typeof(player) ~= "Instance" then'), fn.index('player = nil'))
        self.assertLess(fn.index('player = nil'), fn.index('player and player:GetAttribute("BETA_Pick")'))


if __name__ == "__main__":
    unittest.main()
