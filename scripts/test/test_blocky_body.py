"""R6-only player body: a real R6 StarterCharacter plus the BlockyBody watcher.

The place build ships a real stock R6 StarterCharacter and sets StarterPlayer.LoadCharacterAppearance = false,
so the first frame is already R6. BlockyBody copies the player's look onto R6 and swaps any loaded non-R6
body for stock R6 with the same look.
Source-level checks only; no Studio or Play read exists in this workspace.
"""

from __future__ import annotations

import json
import pathlib
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
BODY = SRC / "server" / "BlockyBody.luau"
CONFIG = SRC / "shared" / "Config.luau"
PROJECT = ROOT / "projects" / "hidden-gems-beta" / "default.project.json"
MODEL = SRC / "world" / "StarterCharacter.rbxmx"

R6_PARTS = {"HumanoidRootPart", "Torso", "Head", "Left Arm", "Right Arm", "Left Leg", "Right Leg"}
R6_JOINTS = {"RootJoint", "Neck", "Left Shoulder", "Right Shoulder", "Left Hip", "Right Hip"}
R15_PARTS = {"UpperTorso", "LowerTorso", "LeftUpperArm", "RightUpperArm", "LeftLowerArm",
             "RightLowerArm", "LeftHand", "RightHand", "LeftUpperLeg", "RightUpperLeg",
             "LeftLowerLeg", "RightLowerLeg", "LeftFoot", "RightFoot"}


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

    def test_start_keeps_the_r6_starter_and_turns_auto_appearance_off(self) -> None:
        start = self.function("start")
        self.assertIn("StarterPlayer.LoadCharacterAppearance = false", start)
        self.assertNotIn("LoadCharacterAppearance = true", self.code)
        self.assertIn('StarterPlayer:FindFirstChild("StarterCharacter")', start)
        self.assertNotIn("blocked:Destroy()", start)
        self.assertNotIn("player:LoadCharacter()", start)
        self.assertIn("BlockyBody.dress(character)", start)
        self.assertIn("BlockyBody.dress(player.Character)", start)

    def test_project_ships_a_real_r6_starter_character(self) -> None:
        manifest = json.loads(text(PROJECT))
        starter = manifest["tree"]["StarterPlayer"]
        self.assertEqual("StarterPlayer", starter["$className"])
        self.assertEqual(False, starter["$properties"]["LoadCharacterAppearance"])
        self.assertIn("StarterCharacter", starter, "the place build must ship a StarterCharacter")
        model_path = PROJECT.parent / starter["StarterCharacter"]["$path"]
        self.assertTrue(model_path.is_file(), str(model_path))
        root = ET.parse(model_path).getroot()
        model = root.find("Item[@class='Model']")
        self.assertIsNotNone(model, "StarterCharacter.rbxmx has no Model root")
        assert model is not None

        def props(item: ET.Element) -> dict[str, ET.Element]:
            return {child.get("name", ""): child for child in item.findall("Properties/*")}

        def name_of(item: ET.Element) -> str:
            return props(item).get("Name").text or ""

        kids = {name_of(child): child for child in model.findall("Item")}
        parts = {name for name, child in kids.items() if child.get("class") == "Part"}
        self.assertEqual(R6_PARTS, parts)
        self.assertIn("Humanoid", kids)
        self.assertEqual("Humanoid", kids["Humanoid"].get("class"))
        # HumanoidRigType.R6 is token 0; R15 is token 1.
        self.assertEqual("0", props(kids["Humanoid"])["RigType"].text)
        for bad in R15_PARTS:
            self.assertNotIn(bad, kids, "StarterCharacter must not hold R15 part " + bad)

        part_refs = {child.get("referent"): name for name, child in kids.items() if child.get("class") == "Part"}
        joints = {name_of(child): child for child in model.findall(".//Item") if child.get("class") == "Motor6D"}
        self.assertEqual(R6_JOINTS, set(joints))
        expected_links = {
            "RootJoint": ("HumanoidRootPart", "Torso"),
            "Neck": ("Torso", "Head"),
            "Left Shoulder": ("Torso", "Left Arm"),
            "Right Shoulder": ("Torso", "Right Arm"),
            "Left Hip": ("Torso", "Left Leg"),
            "Right Hip": ("Torso", "Right Leg"),
        }
        for name, joint in joints.items():
            jp = props(joint)
            self.assertIn("Part0", jp, name + " has no Part0 link")
            self.assertIn("Part1", jp, name + " has no Part1 link")
            p0 = part_refs.get(jp["Part0"].text)
            p1 = part_refs.get(jp["Part1"].text)
            self.assertEqual(expected_links[name], (p0, p1), name + " links the wrong parts")

    def test_swap_copies_the_look_and_converts_a_loaded_non_r6_body(self) -> None:
        swap = self.function("swap")
        self.assertIn("if humanoid.RigType == Enum.HumanoidRigType.R6 then", swap)
        self.assertIn("humanoid:ApplyDescription(desc)", swap)
        self.assertIn("Players:GetHumanoidDescriptionFromUserIdAsync(player.UserId)", self.body)
        self.assertIn("humanoid:GetAppliedDescription()", self.body)
        self.assertIn("return Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)", self.body)
        self.assertNotIn("Enum.HumanoidRigType.R15", self.body)
        self.assertIn('character:FindFirstChild("HumanoidRootPart")', self.body)
        self.assertIn("newRoot.CFrame = oldRoot.CFrame", self.body)
        self.assertIn("player.Character = model", self.body)
        self.assertIn("character:Destroy()", self.body)
        self.assertIn("return model", self.body)
        # No branch may leave the loaded non-R6 body as the player body.
        self.assertNotIn("body stays as loaded", swap)
        self.assertIn('Instance.new("HumanoidDescription")', self.body)
        self.assertIn("Enum.HumanoidRigType.R6", self.body)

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

    def test_the_watcher_copies_look_without_body_or_hipheight_writes(self) -> None:
        for forbidden in ('Instance.new("Decal")', "face.Texture", "Humanoid.HipHeight =",
                          "RightGripAttachment", "Motor6D"):
            self.assertNotIn(forbidden, self.code, "R6 body watcher must not write " + forbidden)
        self.assertIn("ApplyDescription", self.code)
        block = re.search(r"Config\.BLOCKY_BODY = \{(.*?)\n\}", self.config, re.S)
        self.assertIsNotNone(block, "Config has no BLOCKY_BODY table")
        self.assertIn("enabled = true", block.group(1))

    def test_the_switch_changes_nothing_at_all(self) -> None:
        start = self.function("start")
        guard = start.index("if BODY.enabled == false then")
        self.assertLess(guard, start.index("StarterPlayer.LoadCharacterAppearance = false"))
        self.assertLess(guard, start.index(":Connect("))
        self.assertIn("return false", start[guard:])
        dress = self.function("dress")
        self.assertIn("return BlockyBody.swap(character) ~= nil", dress)


if __name__ == "__main__":
    unittest.main()
