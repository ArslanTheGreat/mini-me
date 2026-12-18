"""Pass 28 round 13: PickaxeSwing.watchCharacter refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round13Test(unittest.TestCase):
    def test_round_13_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function watchCharacter(character)"):code.index("local function watchPlayer(player)")]
        guard = 'if typeof(character) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('character:FindFirstChildOfClass("Humanoid")'))
        block = fn[fn.index(guard):fn.index('character:FindFirstChildOfClass("Humanoid")')]
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
