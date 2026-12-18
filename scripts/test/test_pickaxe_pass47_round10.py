"""Pass 47 round 10: PickaxeClip.nextStage refuses a non-table or malformed PATTERN_NEXT row."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIP = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only(CLIP.read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.nextStage(stage: number)"):code.index("function PickaxeClip.contactFramesText")]
        guard = 'if type(PickaxeClip.PATTERN_NEXT) ~= "table" then'
        read = "return PickaxeClip.PATTERN_NEXT[n]"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertIn("local nextStage = PickaxeClip.PATTERN_NEXT[n]", fn)
        self.assertIn("if type(nextStage) ~= \"number\" or nextStage < 1 then", fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return 1", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
