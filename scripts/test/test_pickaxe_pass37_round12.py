"""Pass 37 round 12: PickaxeClip.patternStep refuses a non-number resets counter before tonumber.

New in pass 37: Pass 19 round 5 guarded a corrupted resets counter after tonumber; the raw table or boolean value was not guarded.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternStep"):len(code)]
        guard = 'if type(state.resets) ~= "number" and type(state.resets) ~= "string" then'
        reset = "state.resets = 0"
        read = "local resets = tonumber(state.resets)"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
