"""Pass 26 round 14: MineLife.swingReach refuses a non-Vector3 direction."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round14Test(unittest.TestCase):
    def test_round_14_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function swingReach(player: Player, dir: Vector3?)"):code.index("local function pickaxeInHand")]
        for line in ['if typeof(dir) ~= "Vector3" then', 'dir = nil']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(dir) ~= "Vector3" then')
        self.assertLess(guard, fn.index('local aim = dir'))
        block = fn[guard:fn.index('local aim = dir')]
        self.assertIn('dir = nil', block)


if __name__ == "__main__":
    unittest.main()
