"""R6-only player body: the black starter rig is removed and any loaded R15 body swaps to stock R6
with the player's own look.

Source-level checks only; no Studio or Play read exists in this workspace.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
BODY = SRC / "server" / "BlockyBody.luau"
CONFIG = SRC / "shared" / "Config.luau"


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
        start = self.body.index("function BlockyBody.%s(" % name)
        rest = self.body.find("\nfunction BlockyBody.", start + 10)
        return self.body[start:rest if rest != -1 else len(self.body)]

    def test_start_removes_the_black_starter_rig_and_hooks_swaps(self) -> None:
        start = self.function("start")
        self.assertIn("StarterPlayer.LoadCharacterAppearance = true", start)
        self.assertNotIn("LoadCharacterAppearance = false", self.code)
        self.assertIn('StarterPlayer:FindFirstChild("StarterCharacter")', start)
        self.assertIn("blocked:Destroy()", start)
        self.assertIn("player:LoadCharacter()", start)
        self.assertIn("BlockyBody.dress(character)", start)
        self.assertIn("BlockyBody.dress(player.Character)", start)
        self.assertLess(start.index("blocked:Destroy()"), start.index("Players.PlayerAdded:Connect(hook)"))

    def test_swap_converts_a_loaded_r15_body_to_stock_r6_with_the_look(self) -> None:
        swap = self.function("swap")
        self.assertIn("if humanoid.RigType == Enum.HumanoidRigType.R6 then", swap)
        self.assertIn("return character", swap)
        self.assertIn("humanoid:GetAppliedDescription()", swap)
        self.assertIn("Players:GetHumanoidDescriptionFromUserIdAsync(player.UserId)", swap)
        self.assertIn("return Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)", swap)
        self.assertNotIn("Enum.HumanoidRigType.R15", self.body)
        self.assertIn('character:FindFirstChild("HumanoidRootPart")', swap)
        self.assertIn("newRoot.CFrame = oldRoot.CFrame", swap)
        self.assertIn("player.Character = model", swap)
        self.assertIn("character:Destroy()", swap)
        self.assertIn("return model", swap)
        # No branch may leave the loaded non-R6 body as the player body.
        self.assertNotIn("body stays as loaded", swap)
        self.assertIn("Instance.new(\"HumanoidDescription\")", swap)
        self.assertIn("Enum.HumanoidRigType.R6", swap)

    def test_start_is_early_and_idempotent_on_every_spawn(self) -> None:
        start = self.function("start")
        self.assertIn("if BlockyBody._started then", start)
        self.assertIn("BlockyBody._started = true", start)
        self.assertIn("player.CharacterAdded:Connect(function(character)", start)
        self.assertIn("BlockyBody.dress(character)", start)
        boot = text(SRC / "server" / "UltimateBoot.luau")
        self.assertLess(boot.index("BlockyBody.start()"), boot.index("GirlUltimate.start()"),
                        "BlockyBody must start before the rest of server boot")
        cards = text(SRC / "server" / "GirlCards.luau")
        self.assertIn('require(script.Parent:WaitForChild("BlockyBody")).start()', cards)
        self.assertLess(cards.index('require(script.Parent:WaitForChild("BlockyBody")).start()'),
                        cards.index('require(script.Parent:WaitForChild("TreeDepth")).start()'))

    def test_projects_have_no_starter_character_rig(self) -> None:
        import json
        for name in ("hidden-gems", "hidden-gems-beta"):
            manifest = json.loads(text(ROOT / "projects" / name / "default.project.json"))
            starter = manifest.get("tree", {}).get("StarterPlayer", {})
            self.assertNotIn("StarterCharacter", starter, name + " must not ship a StarterCharacter rig")

    def test_swap_never_writes_face_body_or_hipheight(self) -> None:
        for forbidden in ('Instance.new("Decal")', "face.Texture", "AddAccessory",
                          "BodyColors", ".Shirt", ".Pants", "Humanoid.HipHeight =",
                          "RightGripAttachment", "Motor6D"):
            self.assertNotIn(forbidden, self.code, "R6 body swap must not write " + forbidden)
        block = re.search(r"Config\.BLOCKY_BODY = \{(.*?)\n\}", self.config, re.S)
        self.assertIsNotNone(block, "Config has no BLOCKY_BODY table")
        self.assertIn("enabled = true", block.group(1))

    def test_the_switch_changes_nothing_at_all(self) -> None:
        start = self.function("start")
        guard = start.index("if BODY.enabled == false then")
        self.assertLess(guard, start.index("StarterPlayer.LoadCharacterAppearance = true"))
        self.assertLess(guard, start.index(":Connect("))
        self.assertIn("return false", start[guard:])
        dress = self.function("dress")
        self.assertIn("return BlockyBody.swap(character) ~= nil", dress)


if __name__ == "__main__":
    unittest.main()
