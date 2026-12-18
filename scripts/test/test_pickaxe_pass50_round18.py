"""Pass 50 round 18: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass50Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        start = code.index("function PickaxeJuice.windowFrames")
        end = code.index("\nend", start)
        fn = code[start:end]
        guard = 'if endFrame == 0 then'
        body = 'endFrame = 12'
        read = 'if endFrame ~= endFrame or endFrame < 0 or math.abs(endFrame) == math.huge then'
        after = 'endFrame = (tonumber(PickaxeClip.CONTACT_FRAME) or 0) + (tonumber(PickaxeClip.FOLLOW_FRAMES) or 0)'
        for s in (after, guard, body, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(after), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
