"""Pass 37 round 8: PickaxeClip.patternStep refuses a non-number activeStage before tonumber.

New in pass 37: Pass 32 round 4 guarded patternTap activeStage; patternStep read its own activeStage straight into tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round08Test(unittest.TestCase):
    def test_round_08_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternStep"):len(code)]
        guard = 'if type(state.activeStage) ~= "number" and type(state.activeStage) ~= "string" then'
        reset = "state.activeStage = 0"
        read = "local activeStage = tonumber(state.activeStage)"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
