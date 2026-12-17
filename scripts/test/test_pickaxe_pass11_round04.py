"""Pass 11 round 4: PickaxeClip.patternStep rejects infinite dt."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round04Test(unittest.TestCase):
    def test_pattern_step_rejects_infinite_dt(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):code.rindex("return PickaxeClip")]
        self.assertIn("if not step or step ~= step or step < 0 then", fn)
        self.assertIn("if step == math.huge then", fn)
        self.assertLess(fn.index("if not step or step ~= step or step < 0 then"), fn.index("if step == math.huge then"))
        self.assertLess(fn.index("if step == math.huge then"), fn.index("state.idle += step"))


if __name__ == "__main__":
    unittest.main()
