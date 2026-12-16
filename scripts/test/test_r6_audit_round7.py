"""R6 rebuild audit round 7: pickaxe grip lifecycle on the R6 right arm.

Source checks only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
PICKAXE = SRC / "shared" / "Pickaxe.luau"
TOOLOWN = SRC / "server" / "ToolOwn.luau"


class R6Round7Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.pickaxe = PICKAXE.read_text(encoding="utf-8")
        self.own = TOOLOWN.read_text(encoding="utf-8")

    def test_grip_refuses_a_tool_still_in_the_backpack(self) -> None:
        grip = self.pickaxe[self.pickaxe.index("function Pickaxe.grip(tool, character)"):
                             self.pickaxe.index("function Pickaxe.ungrip(tool, character)")]
        guard = grip.index("if tool.Parent ~= character then")
        self.assertIn("return nil", grip[guard:guard + 70])
        self.assertLess(guard, grip.index('local hand = character:FindFirstChild("Right Arm")'),
                        "the equipped-parent guard must run before the hand lookup")
        sync = self.own[self.own.index("elseif id == \"pickaxe\" then"):
                        self.own.index("local summary = string.format(\"[ToolOwn]")]
        self.assertIn("if tool.Parent == player.Character then", sync)
        self.assertLess(sync.index("if tool.Parent == player.Character then"),
                        sync.index("Pickaxe.grip(tool, player.Character)"),
                        "sync must grip only a tool that is already in the character")

    def test_ungrip_clears_only_the_matching_right_arm_hggrip(self) -> None:
        fn = self.pickaxe[self.pickaxe.index("function Pickaxe.ungrip(tool, character)"):
                          self.pickaxe.index("-- Size by measurement")]
        self.assertIn('local hand = character:FindFirstChild("Right Arm")', fn)
        self.assertIn('local joint = hand and hand:FindFirstChild("HGGrip")', fn)
        self.assertIn('joint:IsA("Motor6D")', fn)
        self.assertIn("joint.Part1 == handle", fn)
        self.assertIn("joint:Destroy()", fn)
        self.assertIn("return false", fn)
        for gone in ("RightHand", "LeftHand", "RightUpperArm", "RightLowerArm"):
            self.assertNotIn(gone, fn)

    def test_toolown_detaches_hggrip_on_unequip_with_the_captured_character(self) -> None:
        equip = self.own[self.own.index("local function gripOnEquip(tool, player)"):
                         self.own.index("local function holders(player)")]
        self.assertEqual(1, equip.count("tool.Equipped:Connect(function()"))
        self.assertEqual(1, equip.count("tool.Unequipped:Connect(function()"))
        self.assertIn("local lastChar = nil", equip)
        self.assertIn("lastChar = char", equip)
        self.assertIn("local char = lastChar or player.Character", equip)
        self.assertIn("Pickaxe.ungrip(tool, char)", equip)
        self.assertIn("lastChar = nil", equip)

    def test_grip_stays_on_the_r6_right_arm_without_r15_names(self) -> None:
        self.assertIn('local hand = character:FindFirstChild("Right Arm")', self.pickaxe)
        self.assertIn("local c0, c1 = Pickaxe.gripFrames(handle, hand)", self.pickaxe)
        for name, text in (("Pickaxe.luau", self.pickaxe), ("ToolOwn.luau", self.own)):
            for gone in ("RightHand", "UpperTorso", "LowerTorso", "LeftUpperArm", "RightUpperArm"):
                self.assertNotIn(gone, text, f"{name} still assumes R15 part {gone}")


if __name__ == "__main__":
    unittest.main()
