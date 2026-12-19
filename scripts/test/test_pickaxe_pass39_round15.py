"""Pass 39 round 15: PickaxeJuice.windowFrames refuses a non-number CONTACT_FRAME fallback.

New in pass 39: FOLLOW_FRAME was guarded raw in pass 31; the fallback CONTACT_FRAME was still passed raw to tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.windowFrames(): (number, number)"):code.index("function PickaxeJuice.trailWindow()")]
        raw = 'if type(PickaxeClip.CONTACT_FRAME) ~= "number" and type(PickaxeClip.CONTACT_FRAME) ~= "string" then'
        clear = "PickaxeClip.CONTACT_FRAME = nil"
        fallback = "endFrame = (tonumber(PickaxeClip.CONTACT_FRAME) or 0) + (tonumber(PickaxeClip.FOLLOW_FRAMES) or 0)"
        fallback_if = "if not endFrame or endFrame ~= endFrame or endFrame < 0 or math.abs(endFrame) == math.huge then"
        for line in (fallback_if, raw, clear, fallback):
            self.assertIn(line, fn)
        self.assertLess(fn.index(fallback_if), fn.index(raw))
        self.assertLess(fn.index(raw), fn.index(clear))
        self.assertLess(fn.index(clear), fn.index(fallback))


if __name__ == "__main__":
    unittest.main()
