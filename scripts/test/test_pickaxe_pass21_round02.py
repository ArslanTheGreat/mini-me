"""Pass 21 round 2: PickaxeClip.patternStep sanitizes a corrupted idle clock."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round02Test(unittest.TestCase):
    def test_pattern_step_sanitizes_idle(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):code.rindex("return PickaxeClip")]
        read = "local idle = tonumber(state.idle)"
        guard = "if not idle or idle ~= idle or idle < 0 or math.abs(idle) == math.huge then"
        assign = "state.idle = idle"
        for line in (read, guard, assign):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(assign))
        self.assertLess(fn.index(assign), fn.index("state.idle += step"))

if __name__ == "__main__":
    unittest.main()
