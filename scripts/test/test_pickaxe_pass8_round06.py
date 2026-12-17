"""Pass 8 round 6: MineLifeClient swing input refuses dead/NaN health and seated or ragdolled bodies."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round06Test(unittest.TestCase):
    def test_client_swing_refuses_bad_body(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        swing = code[code.index("local function swing()"):code.index("local patternConn = nil")]
        self.assertIn("(type(hum.Health) == \"number\" and not (hum.Health > 0))", start)
        self.assertIn("hum.Sit == true or hum.PlatformStand == true", start)
        self.assertLess(start.index("not (hum.Health > 0)"), start.index("startPatternLoop()"))
        self.assertLess(start.index("PlatformStand == true"), start.index("PickaxeSwing.faceAim(ch, aim)"))
        self.assertIn("if hum.Sit == true or hum.PlatformStand == true then", swing)
        self.assertIn("(type(hum.Health) == \"number\" and not (hum.Health > 0))", swing)
        self.assertLess(swing.index("PlatformStand == true"), swing.index("local action, stage = PickaxeClip.patternTap(pattern)"))


if __name__ == "__main__":
    unittest.main()
