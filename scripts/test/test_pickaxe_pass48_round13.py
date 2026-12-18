"""Pass 48 round 13: PickaxeSwing.playR6 refuses a missing strike row."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round13Test(unittest.TestCase):
    def test_round_13(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(character, kind, onImpact)")]
        guard = 'if type(strike) ~= "table" then'
        strike = "local strike = PickaxeClip.strike(stage)"
        read = "local startedWall = workspace:GetServerTimeNow()"
        self.assertIn(guard, fn)
        block = fn[fn.index(guard):fn.index(read)]
        self.assertIn("return 0", block)
        self.assertIn("no strike row", block)
        self.assertLess(fn.index(strike), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
