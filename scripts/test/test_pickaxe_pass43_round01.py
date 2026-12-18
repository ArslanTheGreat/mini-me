"""Pass 43 round 1: MineLifeClient.swingGap refuses an infinite tool Cooldown.

New in pass 43: earlier passes guarded Dead/NaN health and cooldown values elsewhere;
swingGap still returned an infinite Cooldown as the gap between swings, freezing the pick.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function swingGap(): number"):code.index("local function swing()")]
        read = "local fromTool = tool and tool:GetAttribute(\"Cooldown\")"
        guard = "if type(fromTool) == \"number\" and fromTool == fromTool and fromTool > 0 and math.abs(fromTool) ~= math.huge then"
        use = "return fromTool"
        for line in (read, guard, use):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(use))


if __name__ == "__main__":
    unittest.main()
