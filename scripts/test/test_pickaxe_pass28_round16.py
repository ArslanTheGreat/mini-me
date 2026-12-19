"""Pass 28 round 16: MineLife.swingGap refuses a non-Instance player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function swingGap(player: Player): number"):code.index("local swingWired = nil")]
        guard = 'if typeof(player) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local ch = player.Character"))
        block = fn[fn.index(guard):fn.index("local ch = player.Character")]
        self.assertIn("PickaxeLadder.GAP_BASE", block)


if __name__ == "__main__":
    unittest.main()
