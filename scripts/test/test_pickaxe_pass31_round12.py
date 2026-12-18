"""Pass 31 round 12: PickaxeJuice.windowFrames refuses a non-number FOLLOW_FRAME."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass31Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        header = "function PickaxeJuice.windowFrames(): (number, number)"
        start = code.index(header)
        fn = code[start:code.index("\nend", start)]
        guard = 'if type(PickaxeClip.FOLLOW_FRAME) ~= "number" and type(PickaxeClip.FOLLOW_FRAME) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("PickaxeClip.FOLLOW_FRAME = nil", fn)
        read = "local endFrame = tonumber(PickaxeClip.FOLLOW_FRAME)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
