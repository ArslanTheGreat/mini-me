"""Pass 48 round 14: PickaxeSwing.playR6 refuses malformed PATTERN_COUNT."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(character, kind, onImpact)")]
        guard = 'if type(PickaxeClip.PATTERN_COUNT) ~= "number" or PickaxeClip.PATTERN_COUNT ~= PickaxeClip.PATTERN_COUNT or math.abs(PickaxeClip.PATTERN_COUNT) == math.huge or PickaxeClip.PATTERN_COUNT < 1 then'
        read = "math.clamp(math.floor(requestedStage), 1, PickaxeClip.PATTERN_COUNT)"
        self.assertIn(guard, fn)
        self.assertIn("PickaxeClip.PATTERN_COUNT = 3", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
