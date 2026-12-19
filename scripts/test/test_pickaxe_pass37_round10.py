"""Pass 37 round 10: PickaxeClip.patternStep refuses a non-number idle clock before tonumber.

New in pass 37: Pass 21 round 2 guarded a corrupted idle after tonumber; the raw table or boolean value was not guarded.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternStep"):len(code)]
        guard = 'if type(state.idle) ~= "number" and type(state.idle) ~= "string" then'
        reset = "state.idle = 0"
        read = "local idle = tonumber(state.idle)"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
