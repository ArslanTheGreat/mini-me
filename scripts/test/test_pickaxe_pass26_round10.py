"""Pass 26 round 10: PickaxeClip.patternTap resets an infinite nextStage."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternTap(state)"):code.index("function PickaxeClip.patternStep")]
        for line in ['if raw == math.huge then', 'raw = 1']:
            self.assertIn(line, fn)
        guard = fn.index('if raw == math.huge then')
        self.assertLess(guard, fn.index('local stage = math.clamp'))
        block = fn[guard:fn.index('local stage = math.clamp')]
        self.assertIn('raw = 1', block)


if __name__ == "__main__":
    unittest.main()
