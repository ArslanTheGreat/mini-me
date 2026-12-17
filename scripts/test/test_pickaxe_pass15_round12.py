"""Pass 15 round 12: PickaxeClip pattern functions refuse a non-table state."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round12Test(unittest.TestCase):
    def test_pattern_functions_refuse_non_table_state(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        reset = code[code.index("function PickaxeClip.patternReset(state)"):code.index("function PickaxeClip.patternTap(state)")]
        tap = code[code.index("function PickaxeClip.patternTap(state)"):code.index("function PickaxeClip.patternStep(state, dt: number)")]
        step = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):code.rindex("return PickaxeClip")]
        guard = 'if type(state) ~= "table" then'
        for fn, ret in ((reset, "return PickaxeClip.newPattern()"), (tap, 'return "ignore", 0'), (step, 'return "idle", 0, 0')):
            self.assertNotIn("if not state then", fn)
            self.assertIn(guard, fn)
            self.assertLess(fn.index(guard), fn.index(ret))
            self.assertIn("end", fn[fn.index(guard):])
            self.assertIn("state.nextStage = 1" if fn is reset else "end", fn)


if __name__ == "__main__":
    unittest.main()
