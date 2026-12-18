"""Pass 47 round 09: PickaxeClip.sampleStrikeR6 refuses a missing strike row or key list."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIP = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only(CLIP.read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.sampleStrikeR6(stage: number, time: number)"):code.index("function PickaxeClip.describe")]
        guard = 'if type(row) ~= "table" or type(row.keys) ~= "table" or #row.keys < 1 then'
        read = "return sampleR6Keys(row.keys, time)"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn('["frame"] = 0', fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
