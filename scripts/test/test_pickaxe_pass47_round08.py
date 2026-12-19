"""Pass 47 round 08: PickaxeClip.sampleR6 refuses a non-table or empty KEYS before sampling."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIP = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round08Test(unittest.TestCase):
    def test_round_08_guard(self) -> None:
        code = code_only(CLIP.read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.sampleR6(time: number)"):code.index("function PickaxeClip.sampleStrikeR6(stage: number, time: number)")]
        guard = 'if type(PickaxeClip.KEYS) ~= "table" or #PickaxeClip.KEYS < 1 then'
        read = "return sampleR6Keys(PickaxeClip.KEYS, time)"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn('["frame"] = 0', fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
