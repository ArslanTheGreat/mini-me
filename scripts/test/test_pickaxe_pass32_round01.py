"""Pass 32 round 01: PickaxeClip.patternTap refuses a non-table state."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternTap(state)"):code.index("function PickaxeClip.patternStep(state, dt: number)")]
        guard = 'if type(state) ~= "table" then'
        self.assertIn("if not state then", fn)
        self.assertIn(guard, fn)
        self.assertIn('return "ignore", 0', fn)
        self.assertLess(fn.index("if not state then"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local activeStage = tonumber(state.activeStage)"))


if __name__ == "__main__":
    unittest.main()
