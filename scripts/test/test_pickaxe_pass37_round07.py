"""Pass 37 round 7: PickaxeClip.patternTap refuses a non-number nextStage before tonumber.

New in pass 37: Pass 32 round 4 guarded patternTap activeStage raw type; nextStage still went straight to tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternTap"):code.index("function PickaxeClip.patternStep")]
        guard = 'if type(state.nextStage) ~= "number" and type(state.nextStage) ~= "string" then'
        reset = "state.nextStage = 1"
        read = "local raw = tonumber(state.nextStage)"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
