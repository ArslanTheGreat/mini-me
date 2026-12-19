"""Pass 21 round 6: PickaxeSwing.playR6 maps an infinite combo stage to stage 1."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round06Test(unittest.TestCase):
    def test_play_r6_infinite_combo_stage(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(character, kind, onImpact)")]
        read = 'local requestedStage = character:GetAttribute("HG_ComboStage")'
        old = "if type(requestedStage) == \"number\" and requestedStage >= 1 then"
        guard = 'if type(requestedStage) == "number" and math.abs(requestedStage) == math.huge then'
        strike = "local strike = PickaxeClip.strike(stage)"
        for line in (read, old, guard, strike):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(old))
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(strike))
        self.assertIn("stage = 1", fn[fn.index(guard):fn.index(strike)])

if __name__ == "__main__":
    unittest.main()
