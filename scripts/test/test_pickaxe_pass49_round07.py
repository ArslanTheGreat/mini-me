"""Pass 49 round 07: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.nextStage(stage: number)"):code.index("function PickaxeClip.contactFramesText(): string", code.index("function PickaxeClip.nextStage(stage: number)"))]
        guard = 'if nextStage ~= nextStage or math.abs(nextStage) == math.huge then'
        read = 'return PickaxeClip.PATTERN_NEXT[n]'
        self.assertIn(guard, fn)
        self.assertIn('if type(nextStage) ~= "number" or nextStage < 1 then', fn)
        self.assertLess(fn.index('if type(nextStage) ~= "number" or nextStage < 1 then'), fn.index(guard))
        self.assertIn('return 1', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
