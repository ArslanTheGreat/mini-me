"""Pass 39 round 16: PickaxeJuice.windowFrames refuses a non-number FOLLOW_FRAMES fallback.

New in pass 39: the single FOLLOW_FRAME was guarded raw in pass 31; the FOLLOW_FRAMES fallback total was still passed raw to tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.windowFrames(): (number, number)"):code.index("function PickaxeJuice.trailWindow()")]
        raw = 'if type(PickaxeClip.FOLLOW_FRAMES) ~= "number" and type(PickaxeClip.FOLLOW_FRAMES) ~= "string" then'
        clear = "PickaxeClip.FOLLOW_FRAMES = nil"
        fallback = "endFrame = (tonumber(PickaxeClip.CONTACT_FRAME) or 0) + (tonumber(PickaxeClip.FOLLOW_FRAMES) or 0)"
        for line in (raw, clear, fallback):
            self.assertIn(line, fn)
        self.assertLess(fn.index(raw), fn.index(clear))
        self.assertLess(fn.index(clear), fn.index(fallback))


if __name__ == "__main__":
    unittest.main()
