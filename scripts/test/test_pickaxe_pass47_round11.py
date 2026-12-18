"""Pass 47 round 11: wristOf refuses a non-table WRIST_DEG or key before indexing the frame."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIP = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round11Test(unittest.TestCase):
    def test_round_11_guard(self) -> None:
        code = code_only(CLIP.read_text(encoding="utf-8"))
        fn = code[code.index("local function wristOf(key)"):code.index("local function sampleR6Keys(keys, time: number)")]
        guard = 'if type(PickaxeClip.WRIST_DEG) ~= "table" or type(key) ~= "table" then'
        frame_guard = 'if type(key.frame) ~= "number" then'
        read = "return PickaxeClip.WRIST_DEG[key.frame] or 0"
        self.assertIn(guard, fn)
        self.assertIn(frame_guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(frame_guard))
        self.assertLess(fn.index(frame_guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
