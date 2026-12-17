"""Pass 16 round 15: MineLifeClient.startStrike rolls back the pattern and cooldown when PickaxeSwing.play refuses."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round15Test(unittest.TestCase):
    def test_start_strike_rolls_back_refused_play(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        arm = code[code.index("local function swingArm(onImpact)"):code.index("local function toolOnCharacter()")]
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        guard = "if not swingLength or swingLength <= 0 then"
        self.assertIn("return PickaxeSwing.play(ch, \"swing\", onImpact)", arm)
        self.assertIn("local swingLength = swingArm(function()", start)
        self.assertIn(guard, start)
        block = start[start.index(guard):]
        for expected in ("PickaxeClip.patternReset(pattern)", "stopPatternLoop()", "publishPattern(0, \"idle\", false)", "nextSwingAt = 0", "return"):
            self.assertIn(expected, block)
        self.assertLess(start.index("sent = true"), start.index(guard))


if __name__ == "__main__":
    unittest.main()
