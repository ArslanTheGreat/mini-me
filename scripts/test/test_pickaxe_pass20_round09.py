"""Pass 20 round 9: PickaxeJuice.windowFrames rejects a non-finite FOLLOW_FRAME."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round09Test(unittest.TestCase):
    def test_window_frames_rejects_non_finite_end(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.windowFrames(): (number, number)"):code.index("function PickaxeJuice.trailWindow()")]
        lines = [
            "local endFrame = tonumber(PickaxeClip.FOLLOW_FRAME)",
            "if not endFrame or endFrame ~= endFrame or endFrame < 0 or math.abs(endFrame) == math.huge then",
            "endFrame = (tonumber(PickaxeClip.CONTACT_FRAME) or 0) + (tonumber(PickaxeClip.FOLLOW_FRAMES) or 0)",
            "endFrame = 12",
            "return 0, endFrame",
        ]
        for line in lines:
            self.assertIn(line, fn)
        idx = fn.index(lines[0])
        for line in lines[1:]:
            idx = fn.index(line, idx)
        self.assertNotIn('local endFrame = PickaxeClip.FOLLOW_FRAME', fn)


if __name__ == "__main__":
    unittest.main()
