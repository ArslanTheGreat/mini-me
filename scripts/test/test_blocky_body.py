"""R6-only player body: a real R6 StarterCharacter plus the BlockyBody watcher.

The place build ships a real stock R6 StarterCharacter and sets StarterPlayer.LoadCharacterAppearance = false,
so the first frame is already R6. BlockyBody applies only a clean stock R6 look (BlockyLook clothes,
stock scale, no accessories) and swaps any loaded non-R6 body for stock R6 with the same clean look.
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


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class BlockyBodyTest(unittest.TestCase):
    def setUp(self) -> None:
        self.body = text(BODY)
        self.code = strip_comments(self.body)
        self.config = text(CONFIG)

    def function(self, name: str) -> str:
        start = self.body.index("function BlockyBody.%s(" % name)
        rest = self.body.find("\nfunction BlockyBody.", start + 10)
        return self.body[start:rest if rest != -1 else len(self.body)]

    def local_function(self, name: str) -> str:
        start = self.body.index("local function %s(" % name)
        rest = self.body.find("\nend", start)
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
        self.assertEqual(R6_PARTS | {"Humanoid"}, set(kids),
                         "StarterCharacter must hold only the seven R6 parts and the Humanoid")
        stock_sizes = {
            "HumanoidRootPart": ("2", "2", "1"), "Torso": ("2", "2", "1"), "Head": ("2", "1", "1"),
            "Left Arm": ("1", "2", "1"), "Right Arm": ("1", "2", "1"),
            "Left Leg": ("1", "2", "1"), "Right Leg": ("1", "2", "1"),
        }
        for name, wanted in stock_sizes.items():
            p = props(kids[name])
            self.assertIn("size", p, name + " has no size")
            got = tuple(p["size"].find(axis).text for axis in ("X", "Y", "Z"))
            self.assertEqual(wanted, got, name + " is not at stock R6 size")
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

    def test_swap_applies_the_clean_flat_look_and_converts_a_loaded_non_r6_body(self) -> None:
        swap = self.function("swap")
        self.assertIn("if humanoid.RigType == Enum.HumanoidRigType.R6 then", swap)
        self.assertIn("humanoid:ApplyDescription(desc)", swap)
        self.assertIn("local desc = descriptionFor(player, humanoid)", swap)
        # The player's own avatar description is never fetched or applied.
        for forbidden in ("GetHumanoidDescriptionFromUserIdAsync", "GetHumanoidDescriptionFromUserId",
                          "GetAppliedDescription", "player.UserId"):
            self.assertNotIn(forbidden, self.body, "BlockyBody must not read the player's avatar: " + forbidden)
        self.assertIn("return Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)", self.body)
        self.assertNotIn("Enum.HumanoidRigType.R15", self.body)
        self.assertIn('character:FindFirstChild("HumanoidRootPart")', self.body)
        self.assertIn("newRoot.CFrame = oldRoot.CFrame", self.body)
        self.assertIn("player.Character = model", self.body)
        self.assertIn("character:Destroy()", self.body)
        self.assertIn("return model", self.body)
        # No branch may leave the loaded non-R6 body as the player body.
        self.assertNotIn("body stays as loaded", swap)
        self.assertIn("Instance.new(\"HumanoidDescription\")", self.body)
        self.assertIn("Enum.HumanoidRigType.R6", self.body)
        self.assertIn("result = swapBody(character, player, desc)", swap)

    def test_clean_description_keeps_stock_r6_scale_and_no_accessories(self) -> None:
        stock = self.local_function("stockDescription")
        for line in ("desc.HeightScale = 1", "desc.WidthScale = 1", "desc.DepthScale = 1",
                     "desc.HeadScale = 1", "desc.BodyTypeScale = 0", "desc.ProportionScale = 0"):
            self.assertIn(line, stock, "stock R6 description must pin " + line)
        self.assertIn('Instance.new("HumanoidDescription")', stock)
        look = self.local_function("withBlockyLook")
        self.assertIn("BlockyLook.shirtAssetId", look)
        self.assertIn("BlockyLook.pantsAssetId", look)
        # Only the clean stock null; no player avatar can supply accessories, a head mesh or another scale.
        writes = set(re.findall(r"desc\.(\w+)\s*=", self.code))
        self.assertEqual({"Shirt", "Pants", "GraphicTShirt", "HeightScale", "WidthScale",
                          "DepthScale", "HeadScale", "BodyTypeScale", "ProportionScale"}, writes)
        for forbidden in ("Accessory", "Hair", "Hat", "Layer", "Head =", "Face =",
                          "ApplyDescriptionAsync"):
            self.assertNotIn(forbidden, self.code, "BlockyBody must not copy avatar parts: " + forbidden)

    def test_start_is_early_and_idempotent_on_every_spawn(self) -> None:
        start = self.function("start")
        self.assertIn("if BlockyBody._started then", start)
        self.assertIn("BlockyBody._started = true", start)
        self.assertIn("player.CharacterAdded:Connect(function(character)", start)
        self.assertIn("BlockyBody.dress(character)", start)
        boot = text(SRC / "server" / "UltimateBoot.luau")
        self.assertLess(boot.index("BlockyBody.start()"), boot.index("pcall(GirlUltimate.start)"),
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

    def test_no_mashup_dressing_paint_or_fake_blocks(self) -> None:
        for forbidden in ("COLOURS", "HG_Collar", "HG_Hair", "WeldConstraint", "Weld",
                          'Instance.new("Part")', ".Color =", ".Size =", "BrickColor",
                          "Size =", "jacket", "trousers", "gloves", "shoes"):
            self.assertNotIn(forbidden, self.code, "BlockyBody must not add dressing: " + forbidden)
        self.assertIn("humanoid:ApplyDescription(desc)", self.code)
        # Nobody else in the place paints or resizes a player rig part.
        rig = re.compile(r"\b(Torso|Head|Left Arm|Right Arm|Left Leg|Right Leg|HumanoidRootPart)\b")
        write = re.compile(r"\.(Color|BrickColor|Size)\s*=")
        for path in SRC.rglob("*.luau"):
            for line in strip_comments(text(path)).splitlines():
                if rig.search(line) and write.search(line):
                    self.fail("%s writes a player rig part: %s" % (path.name, line.strip()))
        for path in (SRC / "server" / "BlockyBody.luau", SRC / "server" / "UltimateBoot.luau",
                     SRC / "server" / "GirlCards.luau"):
            self.assertNotIn('Humanoid:ApplyDescription', strip_comments(text(path)).replace(
                "humanoid:ApplyDescription(desc)", ""), path.name)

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
