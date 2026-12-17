"""Pass 16 round 19: MineLifeClient.startStrike cancels and rolls back when faceAim refuses the body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round19Test(unittest.TestCase):
    def test_start_strike_cancels_face_aim_refusal(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        guard = "if not PickaxeSwing.faceAim(ch, aim) then"
        self.assertIn(guard, start)
        block = start[start.index(guard):start.index("publishPattern(stage, \"active\", false)")]
        for expected in ("PickaxeClip.patternReset(pattern)", "stopPatternLoop()", "publishPattern(0, \"idle\", false)", "nextSwingAt = 0", "return"):
            self.assertIn(expected, block)
        self.assertLess(start.index("local aimMag = aim.Magnitude"), start.index(guard))


if __name__ == "__main__":
    unittest.main()
