"""Pass 1 round 11: playR6 clears stale HG_SwingDone at the start of every swing."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SWING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round11Test(unittest.TestCase):
    def test_swing_done_is_reset_false_at_start(self) -> None:
        code = strip_comments(SWING.read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6"):code.index("function PickaxeSwing.play(")]
        self.assertIn('character:SetAttribute("HG_SwingDone", false)', play)
        self.assertLess(play.index('character:SetAttribute("HG_SwingDone", false)'), play.index("local strike = PickaxeClip.strike(stage)"))
        self.assertNotIn('character:SetAttribute("HG_SwingDone", true)', play)


if __name__ == "__main__":
    unittest.main()
