"""Pass 49 round 06: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):code.index("return PickaxeClip", code.index("function PickaxeClip.patternStep(state, dt: number)"))]
        guard = 'if type(PickaxeClip.PATTERN_RESET_SECONDS) ~= "number" or PickaxeClip.PATTERN_RESET_SECONDS ~= PickaxeClip.PATTERN_RESET_SECONDS or PickaxeClip.PATTERN_RESET_SECONDS <= 0 or math.abs(PickaxeClip.PATTERN_RESET_SECONDS) == math.huge then'
        read = 'if state.nextStage ~= 1 and state.idle >= PickaxeClip.PATTERN_RESET_SECONDS - PATTERN_EPS then'
        self.assertIn(guard, fn)
        self.assertIn('PickaxeClip.PATTERN_RESET_SECONDS = 1.0', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
