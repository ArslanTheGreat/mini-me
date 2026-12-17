"""Pass 19 round 5: PickaxeClip.patternStep sanitizes a corrupted resets counter."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round05Test(unittest.TestCase):
    def test_pattern_step_sanitizes_resets_counter(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        step = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):]
        old = "state.resets = (state.resets or 0) + 1"
        self.assertNotIn(old, step)
        decl = "local resets = tonumber(state.resets)"
        guard = "if not resets or resets ~= resets or math.abs(resets) == math.huge then"
        write = "state.resets = math.max(0, math.floor(resets)) + 1"
        self.assertIn(decl, step)
        self.assertIn(guard, step)
        self.assertIn(write, step)
        self.assertLess(step.index(decl), step.index(guard))
        self.assertLess(step.index(guard), step.index(write))


if __name__ == "__main__":
    unittest.main()
