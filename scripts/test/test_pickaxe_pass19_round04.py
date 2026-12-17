"""Pass 19 round 4: PickaxeClip.patternStep sanitizes a corrupted loops counter."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round04Test(unittest.TestCase):
    def test_pattern_step_sanitizes_loops_counter(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        step = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):]
        old = "state.loops = (state.loops or 0) + 1"
        self.assertNotIn(old, step)
        decl = "local loops = tonumber(state.loops)"
        guard = "if not loops or loops ~= loops or math.abs(loops) == math.huge then"
        write = "state.loops = math.max(0, math.floor(loops)) + 1"
        self.assertIn(decl, step)
        self.assertIn(guard, step)
        self.assertIn(write, step)
        self.assertLess(step.index(decl), step.index(guard))
        self.assertLess(step.index(guard), step.index(write))


if __name__ == "__main__":
    unittest.main()
