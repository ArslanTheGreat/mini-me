"""Pass 49 round 01: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.contactFramesText(): string"):code.index("function PickaxeClip.describePattern(): string", code.index("function PickaxeClip.contactFramesText(): string"))]
        guard = 'if type(PickaxeClip.PATTERN_CONTACT_FRAMES) ~= "table" then'
        read = 'local parts = {}'
        self.assertIn(guard, fn)
        self.assertIn('return ""', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
