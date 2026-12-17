"""Pickaxe feel pass 1 round 2: carry gate ends on a done swing and holds for all three swings (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CARRY = SRC / "client" / "PickaxeCarry.luau"
CLIP = SRC / "shared" / "PickaxeClip.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"
MINE = SRC / "client" / "MineLifeClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round02SwingGate(unittest.TestCase):
    def test_swing_gate_all_three_stages_and_done(self) -> None:
        c = code(CARRY)
        fn = c[c.index("function PickaxeCarry.isSwinging"):c.index("function PickaxeCarry.targetFor")]
        self.assertIn('if character:GetAttribute("HG_SwingDone") == true then', fn)
        self.assertLess(fn.index("HG_SwingDone"), fn.index("SWING_FRAME_ATTR"))
        self.assertIn("local frame = character:GetAttribute(PickaxeCarry.SWING_FRAME_ATTR)", fn)
        self.assertIn("if type(frame) == \"number\" and frame == frame and frame >= 0 and frame ~= math.huge and frame ~= -math.huge then", fn)
        self.assertIn("return character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR) == PickaxeCarry.COMBO_ACTIVE", fn)
        self.assertNotIn("swingStage", fn, "the carry gate does not exclude any of the three stages")
        self.assertNotIn("HG_SwingStage", fn)

        clip = code(CLIP)
        for name in ('name = "straight down"', 'name = "left diagonal"', 'name = "right diagonal"'):
            self.assertIn(name, clip)
        self.assertIn("PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }", clip)
        swing = code(SWING)
        self.assertIn('character:SetAttribute("HG_SwingFrameNow", pose.frame)', swing)
        self.assertIn('character:SetAttribute("HG_SwingFrameNow", nil)', swing)
        self.assertIn('character:SetAttribute("HG_SwingDone", state.fired)', swing)
        mine = code(MINE)
        self.assertIn('publishPattern(stage, "active", false)', mine)
        self.assertIn('target:SetAttribute("HG_ComboPhase", phase)', mine)


if __name__ == "__main__":
    unittest.main()
