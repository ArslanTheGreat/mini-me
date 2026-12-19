"""Pass 26 round 9: PickaxeClip.patternStep sanitizes an infinite dt."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):code.rindex("return PickaxeClip")]
        for line in ['if step == math.huge then', 'step = 0']:
            self.assertIn(line, fn)
        guard = fn.index('if step == math.huge then')
        self.assertLess(guard, fn.index('state.idle += step'))
        block = fn[guard:fn.index('state.idle += step')]
        self.assertIn('step = 0', block)


if __name__ == "__main__":
    unittest.main()
