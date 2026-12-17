"""R6 rebuild audit round 6: R6 pickaxe hand offset and player movement input path.

Source checks only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
PICKAXE = SRC / "shared" / "Pickaxe.luau"
TOOLOWN = SRC / "server" / "ToolOwn.luau"
LOCOMOTION = SRC / "client" / "Locomotion.luau"

R15_PARTS = (
    "RightHand", "LeftHand", "UpperTorso", "LowerTorso",
    "LeftUpperLeg", "RightUpperLeg", "LeftLowerLeg", "RightLowerLeg",
    "LeftUpperArm", "RightUpperArm", "LeftLowerArm", "RightLowerArm",
    "LeftFoot", "RightFoot",
)
PLAYER_CLIENT = (
    "MineLifeClient", "PickaxeClient", "PlayerMoves", "MoveFeel", "MovePoseRunner",
    "Locomotion", "StancePoseRunner", "FootIK",
)
BOOFY_HUD = (
    ("client", "BagClient"), ("client", "GuidanceHud"), ("client", "HudButtons"),
    ("client", "HudClient"), ("client", "VillageSnipeHud"), ("client", "WalletHud"),
    ("shared", "Config"), ("shared", "HudLayout"), ("server", "Shop"),
)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class R6Round6Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.pickaxe = PICKAXE.read_text(encoding="utf-8")
        self.own = TOOLOWN.read_text(encoding="utf-8")
        self.loco = LOCOMOTION.read_text(encoding="utf-8")

    def test_pickaxe_grip_offset_defaults_to_the_r6_hand_when_no_arm_is_passed(self) -> None:
        arm = re.search(r"local R6_ARM_SIZE = Vector3\.new\(([^)]+)\)", self.pickaxe)
        self.assertIsNotNone(arm)
        arm_y = float(arm.group(1).split(",")[1])
        inset = float(re.search(r"Pickaxe\.R6_HAND_INSET = ([\d.]+)", self.pickaxe).group(1))
        self.assertIn("Pickaxe.R6_HAND_OFFSET = Vector3.new(0, -R6_ARM_SIZE.Y / 2 + Pickaxe.R6_HAND_INSET, 0)", self.pickaxe)
        self.assertAlmostEqual(-0.82, -arm_y / 2 + inset)
        fn = self.pickaxe[self.pickaxe.index("function Pickaxe.gripOffset(hand)"):
                          self.pickaxe.index("function Pickaxe.gripFrames(handle, hand)")]
        self.assertIn('if hand and hand.Name == "Right Arm" then', fn)
        self.assertIn("if not hand then", fn)
        self.assertGreaterEqual(fn.count("return Pickaxe.R6_HAND_OFFSET"), 2,
                                "nil hand must publish the R6 hand offset, not the arm centre")
        self.assertIn("local c0, c1 = Pickaxe.gripFrames(handle)", self.pickaxe,
                      "build attributes must still resolve the R6 hand offset")

    def test_grip_attributes_and_fit_joint_follow_the_r6_right_arm(self) -> None:
        grip = self.pickaxe[self.pickaxe.index("function Pickaxe.grip(tool, character)"):
                             self.pickaxe.index("-- Size by measurement")]
        self.assertIn("local c0, c1 = Pickaxe.gripFrames(handle, hand)", grip)
        self.assertIn('tool:SetAttribute("GripC0", c0)', grip)
        self.assertIn('tool:SetAttribute("GripC1", c1)', grip)
        fit = self.pickaxe[self.pickaxe.index("function Pickaxe.fit(tool)"):]
        self.assertIn('local hand = if owner and owner:IsA("Model") then owner:FindFirstChild("Right Arm") else nil', fit)
        self.assertIn("local c0, c1 = Pickaxe.gripFrames(handle, hand)", fit)
        self.assertIn('local joint = hand and hand:FindFirstChild("HGGrip")', fit)
        self.assertIn("joint.C0 = c0", fit)
        self.assertIn("joint.C1 = c1", fit)
        self.assertGreaterEqual(self.pickaxe.count('tool:SetAttribute("GripC0", c0)'), 3,
                                "build, fit and grip must all publish GripC0")

    def test_toolown_delayed_grip_is_stale_respawn_safe(self) -> None:
        equip = self.own[self.own.index("local function gripOnEquip(tool, player)"):
                         self.own.index("local function holders(player)")]
        self.assertIn("local char = player.Character", equip)
        self.assertIn("Pickaxe.grip(tool, char)", equip)
        check = 'if char and tool:GetAttribute("ToolId") == "pickaxe" and tool.Parent == char and char.Parent and player.Character == char then'
        self.assertIn(check, equip)
        delayed = equip[equip.index("task.delay(0.3, function()"):]
        self.assertIn(check, delayed)
        self.assertNotIn("if tool.Parent then", delayed)
        self.assertIn('joint.Name = "HGGrip"', self.pickaxe)
        self.assertNotIn('"RightHand"', self.pickaxe)

    def test_locomotion_state_path_has_no_dead_animator_loop_and_player_hud_has_no_r15_parts(self) -> None:
        build = self.loco[self.loco.index("local function build(char): boolean"):
                          self.loco.index("local function _play(name: string)")]
        self.assertNotIn("GetPlayingAnimationTracks", build)
        self.assertNotIn('FindFirstChildOfClass("Animator")', build)
        self.assertIn("return true", build)
        self.assertNotIn("return loaded > 0", build)
        self.assertIn("for attempt = 1, 5 do", self.loco)
        for name in PLAYER_CLIENT:
            text = (SRC / "client" / (name + ".luau")).read_text(encoding="utf-8")
            for part in R15_PARTS:
                self.assertNotIn(part, text, f"{name}.luau still assumes R15 part {part}")
        for folder, name in BOOFY_HUD:
            text = (SRC / folder / (name + ".luau")).read_text(encoding="utf-8")
            for part in R15_PARTS:
                self.assertNotIn(part, text, f"read-only HUD {name}.luau assumes R15 part {part}")


if __name__ == "__main__":
    unittest.main()
