"""Pass 37 round 9: PickaxeClip.patternStep refuses a non-number elapsed clock before tonumber.

New in pass 37: Pass 21 round 1 guarded a corrupted elapsed after tonumber; the raw table or boolean value was not guarded.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternStep"):len(code)]
        guard = 'if type(state.elapsed) ~= "number" and type(state.elapsed) ~= "string" then'
        reset = "state.elapsed = 0"
        read = "local elapsed = tonumber(state.elapsed)"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
