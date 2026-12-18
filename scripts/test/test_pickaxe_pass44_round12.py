"""Pass 44 round 12: ToolInput.showSpyglass refuses a bad stored base FOV.

New in pass 44: pass 42 round 16 guarded the camera type; the stored spyglassBase
could still be a non-number, NaN or infinite value written back to FieldOfView.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/ToolInput.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function showSpyglass(onNow: boolean)"):code.index("local function restoreShield()")]
        read = "local base = spyglassBase"
        guard = 'if type(base) ~= "number" or base ~= base or math.abs(base) == math.huge then'
        write = "cam.FieldOfView = base"
        self.assertIn(read, fn)
        self.assertIn(guard, fn)
        self.assertIn(write, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(write))


if __name__ == "__main__":
    unittest.main()
