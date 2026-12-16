"""Pass 1 round 5: PickaxeSwing.playR6 refuses a direct call with no pickaxe in the character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SWING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round05Test(unittest.TestCase):
    def test_play_r6_requires_pickaxe_tool_before_shoulder_write(self) -> None:
        code = strip_comments(SWING.read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("local stage = 1")]
        self.assertIn("local tool = toolOf(character)", play)
        self.assertIn("if not tool then", play)
        self.assertIn('print("[Swing] no pickaxe in hand: swing refused")', play)
        self.assertIn("return 0", play)
        self.assertNotIn("Bare hands still swing", code)


if __name__ == "__main__":
    unittest.main()
