"""Pass 47 round 12: normalizeStage refuses a non-table or empty STRIKES before counting it."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIP = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only(CLIP.read_text(encoding="utf-8"))
        fn = code[code.index("local function normalizeStage(stage): number"):code.index("function PickaxeClip.strike(stage: number)")]
        guard = 'if type(PickaxeClip.STRIKES) ~= "table" or #PickaxeClip.STRIKES < 1 then'
        read = "return math.clamp(math.floor(n), 1, #PickaxeClip.STRIKES)"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return 1", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
