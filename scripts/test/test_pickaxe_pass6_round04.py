"""Pass 6 round 4: PickaxeSwing.playR6 refuses a seated or ragdolled Humanoid."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round04Test(unittest.TestCase):
    def test_play_r6_refuses_seated_or_ragdolled(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau").read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6"):code.index("local shoulder = r6JointOf(character, PickaxeClip.R6_SHOULDER)")]
        self.assertIn("if hum.Sit == true or hum.PlatformStand == true then", play)
        self.assertIn('print("[Swing] seated or ragdolled: no swing")', play)
        self.assertLess(play.index("no living Humanoid: no swing"), play.index("seated or ragdolled: no swing"))


if __name__ == "__main__":
    unittest.main()
