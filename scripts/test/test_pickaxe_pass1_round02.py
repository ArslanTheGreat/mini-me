"""Pass 1 round 2: a bare hand click does nothing; swing requires a pickaxe in hand."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round02Test(unittest.TestCase):
    def test_swing_requires_pickaxe_in_hand_before_pattern_or_arm(self) -> None:
        code = strip_comments(CLIENT.read_text(encoding="utf-8"))
        swing = code[code.index("local function swing()"):code.index("local patternConn = nil")]
        self.assertIn("if not toolOnCharacter() then", swing)
        self.assertIn("bare hand does nothing", swing)
        self.assertLess(swing.index("if not toolOnCharacter() then"), swing.index("PickaxeClip.patternTap(pattern)"))
        self.assertNotIn("PickaxeSwing.play", swing)
        self.assertNotIn("ev:FireServer", swing)


if __name__ == "__main__":
    unittest.main()
