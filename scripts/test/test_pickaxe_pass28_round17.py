"""Pass 28 round 17: PhysicalMining.pickaxeInHand refuses a non-Instance player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round17Test(unittest.TestCase):
    def test_round_17_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function pickaxeInHand(player: Player): Tool?"):code.index("local function ladderModule()")]
        guard = 'if typeof(player) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local char = player.Character"))
        block = fn[fn.index(guard):fn.index("local char = player.Character")]
        self.assertIn("return nil", block)


if __name__ == "__main__":
    unittest.main()
