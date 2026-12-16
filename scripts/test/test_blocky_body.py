"""R6 only: the place's real R6 StarterCharacter is kept, so no R15 player model is ever created.

Rules checked:
  1. the real R6 `StarterCharacter` is kept (never destroyed) and `LoadCharacterAppearance = false`;
  2. the player's own look is applied to the R6 rig in `CharacterAdded` on the server with
     `Humanoid:ApplyDescription`, with a stock R6 rebuild from the same HumanoidDescription as fallback;
  3. the guard never writes face, body, clothes or `HipHeight` (R6 uses 0);
  4. every character is logged with its rig type and part names, and an R15 player character is logged;
  5. the one switch off changes nothing and `dress` leaves a stock R6 rig alone.

No dummy rig: the rules are read from the module's own source, in the order the server runs it.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
BODY = SRC / "server" / "BlockyBody.luau"
CONFIG = SRC / "shared" / "Config.luau"
STANCE_RUNNER = SRC / "client" / "StancePoseRunner.luau"
STANCE_POSE = SRC / "shared" / "StancePose.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_comments(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


class BlockyBodyTest(unittest.TestCase):
    def setUp(self) -> None:
        self.body = text(BODY)
        self.code = strip_comments(self.body)
        self.config = text(CONFIG)

    def function(self, name: str) -> str:
        """The source of one top-level function, up to the next one."""
        start = self.body.index("function BlockyBody.%s(" % name)
        rest = self.body.find("\nfunction BlockyBody.", start + 10)
        return self.body[start:rest if rest != -1 else len(self.body)]

    def test_real_r6_starter_is_kept_and_appearance_is_off(self) -> None:
        start = self.function("start")
        self.assertIn("StarterPlayer.LoadCharacterAppearance = false", start,
                      "the platform must not write its own appearance over the R6 rig")
        self.assertNotIn("LoadCharacterAppearance = true", self.code)
        self.assertIn('StarterPlayer:FindFirstChild("StarterCharacter")', start,
                      "the real R6 StarterCharacter is read and kept")
        self.assertIn("StarterCharacter kept=", start)
        for forbidden in ("blocked:Destroy()", "player:LoadCharacter()", "StarterCharacter\\\":Destroy"):
            self.assertNotIn(forbidden, self.code,
                             "the R6 StarterCharacter must stay and no spawn is forced through LoadCharacter")
        self.assertLess(start.index("StarterPlayer.LoadCharacterAppearance = false"),
                        start.index("Players.PlayerAdded:Connect(hook)"),
                        "the settings are set before players are hooked")

    def test_look_is_applied_to_the_r6_rig_in_character_added(self) -> None:
        self.assertIn("Players:GetHumanoidDescriptionFromUserId(player.UserId)", self.code,
                      "the player's own HumanoidDescription is the look source")
        self.assertIn("humanoid:ApplyDescription(description)", self.code,
                      "the look is applied to the existing R6 rig in CharacterAdded")
        self.assertIn("Players:CreateHumanoidModelFromDescription(description, Enum.HumanoidRigType.R6)", self.code,
                      "the stock R6 fallback is built from that description at rig type R6")
        self.assertIn("player.Character = model", self.code, "the rebuilt R6 rig becomes the player's character")
        self.assertIn("oldCharacter:Destroy()", self.code, "the old model is removed")
        self.assertIn("model:PivotTo(oldRoot.CFrame)", self.code, "the rebuilt R6 rig takes the old root's place")
        hook = self.body[self.body.index("local function onCharacter("):self.body.index("\tlocal function hook(player)")]
        self.assertIn("BlockyBody.forceR6(player, character)", hook,
                      "CharacterAdded checks the rig type on the server")
        self.assertIn("applyLook(player, character)", hook,
                      "CharacterAdded applies the player's look to the R6 rig")
        self.assertIn("player.CharacterAdded:Connect(function(character)", self.function("start"))
        self.assertIn("humanoid.RigType ~= Enum.HumanoidRigType.R6", self.code,
                      "the guard must act on a non-R6 (R15) character")

    def test_every_character_and_any_r15_is_logged(self) -> None:
        self.assertIn("rig=%s parts=%d[%s] r15parts=%s", self.code)
        self.assertIn("R15 player character seen in Workspace", self.code)
        self.assertIn("logCharacter(player, character)", self.code)
        self.assertIn("logCharacter(player, model)", self.code)

    def test_no_face_body_colour_clothes_or_hipheight_writes(self) -> None:
        for forbidden in ('Instance.new("Decal")', "face.Texture", "AddAccessory",
                          "BodyColors", ".Shirt", ".Pants", "Humanoid.HipHeight =", "RightGripAttachment"):
            self.assertNotIn(forbidden, self.code, "avatar guard must not write " + forbidden)
        self.assertIn("HipHeight", self.body,
                      "the comment must keep recording that R6 uses HipHeight 0")
        block = re.search(r"Config\.BLOCKY_BODY = \{(.*?)\n\}", self.config, re.S)
        self.assertIsNotNone(block, "Config has no BLOCKY_BODY table")
        self.assertIn("enabled = true", block.group(1))

    def test_dress_checks_r6_and_leaves_the_body_alone(self) -> None:
        dress = self.function("dress")
        self.assertIn("humanoid.RigType ~= Enum.HumanoidRigType.R6", dress,
                      "dress must accept only the stock R6 avatar")
        self.assertIn("return false", dress)
        self.assertIn("return true", dress)
        for forbidden in ("Motor6D", ".Joint", ".Size =", ".Scale ="):
            self.assertNotIn(forbidden, self.code, "the guard changes the rig's %s" % forbidden)
        start = self.function("start")
        self.assertIn("BlockyBody.dress(character)", start)
        self.assertIn("onCharacter(player, player.Character)", start)

    def test_stance_swing_and_move_are_r6_only_paths(self) -> None:
        runner = strip_comments(text(STANCE_RUNNER))
        self.assertIn("humanoid.RigType ~= Enum.HumanoidRigType.R6", runner)
        self.assertNotIn("AnimationConstraint", runner)
        self.assertNotIn("R15", runner)
        pose = strip_comments(text(STANCE_POSE))
        self.assertNotIn("R15", pose)
        swing = strip_comments(text(SWING))
        self.assertIn("local function r6JointOf(character, name: string)", swing)
        self.assertIn('print("[Swing] no Right Shoulder on this rig: no swing")', swing)
        self.assertNotIn("shoulderBridge", swing)
        self.assertNotIn('rig = "R15"', swing)
        self.assertNotIn("HG_SwingRig", swing)
        self.assertNotIn("AnimationConstraint", swing)
        self.assertNotIn("RightHand", swing)
        self.assertNotIn("RightUpperArm", swing)

    def test_the_switch_changes_nothing_at_all(self) -> None:
        start = self.function("start")
        guard = start.index("if BODY.enabled == false then")
        self.assertLess(guard, start.index("StarterPlayer.LoadCharacterAppearance = false"),
                        "the appearance is switched off before the switch is read")
        self.assertLess(guard, start.index(":Connect("), "a connection is made while the switch is off")
        self.assertIn("return false", start[guard:], "a disabled guard still starts")
        self.assertIn("BlockyBody.dress(character)", start)


if __name__ == "__main__":
    unittest.main()
