"""Pass 36 round 19: ToolOwn.holders refuses a non-Instance player"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round19Test(unittest.TestCase):
    def test_round_19_holders_player(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function holders(player)"):code.index("local function retireExtra")]
        guard = 'if typeof(player) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("player:FindFirstChildOfClass(\"Backpack\")"))
        block = fn[fn.index(guard):fn.index("player:FindFirstChildOfClass(\"Backpack\")")]
        self.assertIn("return {}", block)


if __name__ == "__main__":
    unittest.main()
