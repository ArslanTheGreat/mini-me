"""Pass 24 round 3: PickaxeClip.sampleR6Keys sanitizes a non-finite wrist joint angle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round03Test(unittest.TestCase):
    def test_wrist_uses_the_angle_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function sampleR6Keys(keys, time: number)"):code.index("function PickaxeClip.sampleR6(time: number)")]
        row = fn[fn.index("local function row(k)"):]
        self.assertIn("local function wristOf(key)", code)
        self.assertIn("return PickaxeClip.WRIST_DEG[key.frame] or 0", code)
        for line in ("local out = {", "wrist = wristOf(k),", "out.wrist = angle(out.wrist)", "return out"):
            self.assertIn(line, row)
        self.assertLess(fn.index("local function angle(value)"), fn.index("local function row(k)"))
        self.assertLess(row.index("wrist = wristOf(k),"), row.index("out.wrist = angle(out.wrist)"))
        self.assertLess(row.index("out.wrist = angle(out.wrist)"), row.index("return out"))


if __name__ == "__main__":
    unittest.main()
