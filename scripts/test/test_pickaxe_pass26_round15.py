"""Pass 26 round 15: MineLife.swingGap resets a non-finite BETA_Pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function swingGap(player: Player): number"):code.index("local swingWired = nil")]
        for line in ['if type(pick) ~= "number" or pick ~= pick or math.abs(pick) == math.huge then', 'pick = 1']:
            self.assertIn(line, fn)
        guard = fn.index('if type(pick) ~= "number" or pick ~= pick or math.abs(pick) == math.huge then')
        self.assertLess(guard, fn.index('local pickIndex = math.clamp'))
        block = fn[guard:fn.index('local pickIndex = math.clamp')]
        self.assertIn('pick = 1', block)


if __name__ == "__main__":
    unittest.main()
