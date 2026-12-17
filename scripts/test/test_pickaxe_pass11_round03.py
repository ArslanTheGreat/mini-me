"""Pass 11 round 3: PickaxeClip.patternStep sanitizes corrupted elapsed and idle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round03Test(unittest.TestCase):
    def test_pattern_step_sanitizes_corrupted_counters(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):code.rindex("return PickaxeClip")]
        for line in (
            "local elapsed = tonumber(state.elapsed)",
            "state.elapsed = elapsed",
            "local idle = tonumber(state.idle)",
            "state.idle = idle",
            "state.loops = math.floor(loops)",
            "state.resets = math.floor(resets)",
        ):
            self.assertIn(line, fn)
        self.assertIn("if not elapsed or not (elapsed >= 0) or elapsed == math.huge then", fn)
        self.assertIn("if not idle or not (idle >= 0) or idle == math.huge then", fn)
        self.assertLess(fn.index("state.idle = idle"), fn.index("state.idle += step"))
        self.assertLess(fn.index("state.elapsed = elapsed"), fn.index("state.elapsed += step"))


if __name__ == "__main__":
    unittest.main()
