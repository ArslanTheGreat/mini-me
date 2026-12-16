"""R6 only forced in code: the avatar guard swaps any R15 character for a stock R6 rig.

Rules checked:
  1. the black `StarterCharacter` is removed and the platform's appearance loader is on;
  2. an R15 character is swapped for a stock R6 rig built from the player's own HumanoidDescription
     (body colours, shirt, pants, head, hats the R6 rig can wear), at the old root CFrame;
  3. the guard never writes face, body, clothes or `HipHeight` (R6 uses 0);
  4. the one switch off changes nothing and `dress` leaves a stock R6 rig alone.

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

    def test_real_avatar_loads_in_r6_without_the_black_starter_rig(self) -> None:
        start = self.function("start")
        self.assertIn("StarterPlayer.LoadCharacterAppearance = true", start,
                      "the platform must load the player's own avatar look")
        self.assertNotIn("LoadCharacterAppearance = false", self.code)
        self.assertIn('StarterPlayer:FindFirstChild("StarterCharacter")', start,
                      "the all-black starter rig must be removed")
        self.assertIn("blocked:Destroy()", start)
        self.assertIn("player:LoadCharacter()", start, "a character already spawned from the template is refreshed")
        self.assertLess(start.index("blocked:Destroy()"), start.index("Players.PlayerAdded:Connect(hook)"),
                        "the starter rig must go before players spawn")

    def test_r15_character_is_swapped_for_stock_r6_with_player_description(self) -> None:
        self.assertIn("Players:GetHumanoidDescriptionFromUserId(player.UserId)", self.code,
                      "the player's own HumanoidDescription is the look source")
        self.assertIn("Players:CreateHumanoidModelFromDescription(description, Enum.HumanoidRigType.R6)", self.code,
                      "the stock R6 rig is built from that description at rig type R6")
        self.assertIn("player.Character = model", self.code, "the R6 rig becomes the player's character")
        self.assertIn("oldCharacter:Destroy()", self.code, "the R15 model is removed")
        self.assertIn("model:PivotTo(oldRoot.CFrame)", self.code, "the R6 rig takes the old root's place")
        for call in ("BlockyBody.forceR6(player, character)", "BlockyBody.forceR6(player, player.Character)"):
            self.assertIn(call, self.function("start"), "CharacterAdded and an existing character must be checked")
        self.assertIn("humanoid.RigType ~= Enum.HumanoidRigType.R6", self.code,
                      "the guard must act on a non-R6 (R15) character")

    def test_no_face_body_colour_clothes_or_hipheight_writes(self) -> None:
        for forbidden in ('Instance.new("Decal")', "face.Texture", "AddAccessory",
                          "BodyColors", ".Shirt", ".Pants", "Humanoid.HipHeight =", "RightGripAttachment"):
            self.assertNotIn(forbidden, self.code, "avatar guard must not write " + forbidden)
        self.assertIn("HipHeight", self.body,
                      "the comment must keep recording that R6 uses HipHeight 0, not the old R15 2.0")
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
        self.assertIn("BlockyBody.dress(player.Character)", start)

    def test_stance_and_swing_are_r6_only_paths(self) -> None:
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

    def test_the_switch_changes_nothing_at_all(self) -> None:
        start = self.function("start")
        guard = start.index("if BODY.enabled == false then")
        self.assertLess(guard, start.index("StarterPlayer.LoadCharacterAppearance = true"),
                        "the appearance is switched on before the switch is read")
        self.assertLess(guard, start.index(":Connect("), "a connection is made while the switch is off")
        self.assertIn("return false", start[guard:], "a disabled guard still starts")
        self.assertIn("BlockyBody.dress(character)", start)
        self.assertIn("BlockyBody.dress(player.Character)", start)


if __name__ == "__main__":
    unittest.main()
