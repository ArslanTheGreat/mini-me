"""Pass 8 round 7: PickaxeSwing.playR6 refuses a NaN health Humanoid."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round07Test(unittest.TestCase):
    def test_play_r6_refuses_nan_health(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau").read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6"):code.index("local shoulder = r6JointOf(character, PickaxeClip.R6_SHOULDER)")]
        self.assertIn("local liveHealth = hum.Health", play)
        self.assertIn("if type(liveHealth) == \"number\" and not (liveHealth > 0) then", play)
        self.assertLess(play.index("local liveHealth = hum.Health"), play.index("if hum.Sit == true or hum.PlatformStand == true then"))


if __name__ == "__main__":
    unittest.main()
