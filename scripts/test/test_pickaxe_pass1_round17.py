"""Pass 1 round 17: playR6 refuses a dead or missing Humanoid before touching the rig."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SWING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round17Test(unittest.TestCase):
    def test_dead_humanoid_guard_before_shoulder_lookup(self) -> None:
        code = strip_comments(SWING.read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6"):code.index("function PickaxeSwing.play(")]
        self.assertIn('local hum = character:FindFirstChildOfClass("Humanoid")', play)
        self.assertIn("if not hum or hum.Health <= 0 then", play)
        self.assertIn('print("[Swing] no living Humanoid: no swing")', play)
        self.assertLess(play.index("if not hum or hum.Health <= 0 then"), play.index('r6JointOf(character, PickaxeClip.R6_SHOULDER)'))
        self.assertEqual(1, play.count('local hum = character:FindFirstChildOfClass("Humanoid")'))


if __name__ == "__main__":
    unittest.main()
