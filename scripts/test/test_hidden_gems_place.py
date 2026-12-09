"""Regression guard for the empty-place bug: the built place must contain a standable world.

The first published slice had no `Workspace` in its Rojo project. Everything, including the
floor and spawn, was created by a server script at runtime, so a startup failure produced a
completely empty place. A passing `rojo build` did not catch that. These checks inspect the
built XML itself, not just the manifest, so the same omission cannot ship silently again.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import roblox  # noqa: E402

PROJECT = ROOT / "projects" / "hidden-gems"


def _properties(item: ET.Element) -> dict[str, ET.Element]:
    return {child.get("name", ""): child for child in item.findall("Properties/*")}


def _value(item: ET.Element, name: str) -> str | None:
    node = _properties(item).get(name)
    return node.text if node is not None else None


def _name(item: ET.Element) -> str | None:
    return _value(item, "Name")


def _by_name(root: ET.Element, class_name: str, name: str) -> ET.Element | None:
    for item in root.findall(".//Item"):
        if item.get("class") == class_name and _name(item) == name:
            return item
    return None


class HiddenGemsPlaceTests(unittest.TestCase):
    def test_the_rojo_manifest_declares_the_safety_floor_and_spawn(self) -> None:
        manifest = json.loads((PROJECT / "default.project.json").read_text(encoding="utf-8"))
        workspace = manifest["tree"]["Workspace"]
        self.assertEqual(workspace["$className"], "Workspace")

        floor = workspace["FallbackFloor"]
        self.assertEqual(floor["$className"], "Part")
        self.assertEqual(floor["$properties"]["Size"], [260, 2, 260])
        self.assertEqual(floor["$properties"]["CFrame"][1], -1)

        spawn = workspace["FallbackSpawn"]
        self.assertEqual(spawn["$className"], "SpawnLocation")
        self.assertEqual(spawn["$properties"]["CFrame"][1], 0.5)
        self.assertTrue(spawn["$properties"]["Neutral"])
        self.assertEqual(spawn["$properties"]["Duration"], 0)
        self.assertTrue(spawn["$properties"]["Enabled"])

        self.assertEqual(workspace["StaticMap"], {"$path": "src/world/StaticMap.model.json"})
        players = manifest["tree"]["Players"]
        self.assertEqual(players["$className"], "Players")
        self.assertTrue(players["$properties"]["CharacterAutoLoads"])

    def test_the_live_entry_point_requires_the_inspectable_boot_module(self) -> None:
        main = (PROJECT / "src/server/Main.server.luau").read_text(encoding="utf-8")
        boot = (PROJECT / "src/server/Boot.luau").read_text(encoding="utf-8")
        self.assertIn('WaitForChild("Boot")', main)
        self.assertIn("return {}", boot)
        self.assertIn("FallbackFloor", boot)
        self.assertIn("FallbackSpawn", boot)
        self.assertIn("StaticMap", boot)
        self.assertIn("Players.CharacterAutoLoads = true", boot)
        self.assertIn("PickaxeFactory.new(pickaxe_templates[tier.id] or pickaxe_template, level)", boot)
        self.assertIn("EquipTool", boot)
        self.assertIn("tool.Activated", boot)
        self.assertIn("LoadCharacter", boot)
        self.assertIn("WorldMap.build", boot)
        self.assertIn("Characters.start", boot)
        self.assertIn("npc_strike_at", boot)
        characters = (PROJECT / "src/server/Characters.luau").read_text(encoding="utf-8")
        self.assertIn("MicaTheMiner", characters)
        self.assertIn("BramTheForeman", characters)
        self.assertIn("NellTheProspector", characters)
        self.assertIn("HumanoidRigType.R6", characters)
        self.assertIn("Animator", characters)
        factory = (PROJECT / "src/server/Pickaxe.luau").read_text(encoding="utf-8")
        self.assertIn('Instance.new("Tool")', factory)
        self.assertIn("WeldConstraint", factory)
        # Safety geometry must not be reparented into the folder a rebuild destroys.
        self.assertNotIn("fallbackFloor.Parent", boot)
        self.assertNotIn("fallbackSpawn.Parent", boot)

    def test_mining_is_click_only_with_visible_swings_and_four_hit_breaks(self) -> None:
        boot = (PROJECT / "src/server/Boot.luau").read_text(encoding="utf-8")
        client = (PROJECT / "src/client/Main.client.luau").read_text(encoding="utf-8")
        animator = (PROJECT / "src/client/PickaxeAnimator.luau").read_text(encoding="utf-8")
        mining = (PROJECT / "src/shared/Mining.luau").read_text(encoding="utf-8")

        self.assertIn("local DEPOSIT_HITS = Configs.depositHits", boot)
        self.assertIn("Mining.vein_reward", boot)
        self.assertIn("RaycastParams.new", boot)
        self.assertIn("BillboardGui", boot)
        self.assertIn("SWING_R6", boot)
        self.assertIn("SWING_R15", boot)
        self.assertIn("play_swing_animation", boot)
        self.assertIn("One loaded track per player", boot)
        self.assertIn("swingTracks[player] = { animator = animator, rig = rig, track = track }", boot)
        self.assertIn("playerHits: { [Player]: number }", boot)
        self.assertIn("deposit.playerHits[player] = (deposit.playerHits[player] or 0) + 1", boot)
        self.assertIn("math.max(1, deposit.playerHits[player] or 1)", boot)
        self.assertIn("deposit.hits <= 2", boot)
        self.assertIn("tool.Activated", boot)
        # The vein prompt and its hold-to-mine interaction are gone; only the shop keeps a prompt.
        self.assertNotIn("MiningPrompt", boot)
        self.assertIn("HoldDuration = 0.4", boot)
        self.assertIn("Mining.vein_reward", mining)
        self.assertIn("Mining.swing_pose", mining)

        self.assertIn("PickaxeAnimator.start(player)", client)
        self.assertIn("Click to swing", client)
        self.assertIn("LastActionEvent", client)
        self.assertNotIn("Hold E at a glowing vein", client)
        self.assertIn("tool.Activated", animator)
        self.assertIn("Backpack before the character", animator)
        self.assertIn("serial == swing_serial", animator)
        for variant in ("variant", "trail", "flash", "Highlight"):
            self.assertIn(variant, animator)

    def test_the_client_builds_original_portrait_cards_and_a_discovery_reveal(self) -> None:
        client = (PROJECT / "src/client/Main.client.luau").read_text(encoding="utf-8")
        self.assertIn("make_portrait", client)
        self.assertIn("PortraitCard", client)
        self.assertIn("collectionCards", client)
        self.assertIn("show_discovery", client)
        self.assertIn("GemDiscovery", client)
        self.assertIn("NEW GEM DISCOVERED", client)
        self.assertIn("HairSilhouette", client)
        for variant in ("MinerHeadband", "HoodRim", "EmberSpike", "Halo"):
            self.assertIn(variant, client)

    @unittest.skipUnless(roblox.available("rojo"), "rojo not installed; run scripts/setup_tools.sh")
    def test_the_built_place_contains_the_static_world_and_boot_module(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "Hidden Gems.rbxlx"
            result = roblox.rojo_build(PROJECT, output)
            self.assertTrue(result.ok, result.detail())
            self.assertTrue(output.is_file())

            root = ET.parse(output).getroot()
            workspaces = [
                item for item in root.findall(".//Item") if item.get("class") == "Workspace"
            ]
            self.assertEqual(len(workspaces), 1, "Workspace service must be in the place file")

            floor = _by_name(root, "Part", "FallbackFloor")
            spawn = _by_name(root, "SpawnLocation", "FallbackSpawn")
            self.assertIsNotNone(floor, "FallbackFloor missing from the built place")
            self.assertIsNotNone(spawn, "FallbackSpawn missing from the built place")
            assert floor is not None and spawn is not None
            self.assertEqual(_value(floor, "Anchored"), "true")
            self.assertEqual(_value(spawn, "Anchored"), "true")
            self.assertEqual(_value(spawn, "Neutral"), "true")
            self.assertEqual(_value(spawn, "Enabled"), "true")

            floor_cframe = _properties(floor).get("CFrame")
            spawn_cframe = _properties(spawn).get("CFrame")
            self.assertIsNotNone(floor_cframe)
            self.assertIsNotNone(spawn_cframe)
            assert floor_cframe is not None and spawn_cframe is not None
            self.assertEqual(floor_cframe.findtext("Y"), "-1")
            self.assertEqual(spawn_cframe.findtext("Y"), "0.5")

            static_map = _by_name(root, "Folder", "StaticMap")
            self.assertIsNotNone(static_map, "StaticMap missing from the built place")
            vein_count = sum(
                1
                for item in root.findall(".//Item")
                if item.get("class") == "Model" and (_name(item) or "").startswith("CrystalVein")
            )
            self.assertEqual(vein_count, 6, "the edit-view map must show all six veins")
            self.assertIsNotNone(_by_name(root, "Model", "PickaxePad"))
            self.assertIsNotNone(_by_name(root, "Part", "SpawnPylonLeft"))

            mica = _by_name(root, "Model", "MicaPreview")
            self.assertIsNotNone(mica, "MicaPreview missing from the edit-view map")
            assert mica is not None
            mica_parts = [item for item in mica.findall(".//Item") if item.get("class") == "Part"]
            self.assertGreaterEqual(len(mica_parts), 8, "the NPC preview needs a full body")

            players = _by_name(root, "Players", "Players")
            self.assertIsNotNone(players, "Players service missing from the built place")
            assert players is not None
            self.assertEqual(_value(players, "CharacterAutoLoads"), "true")

            self.assertIsNotNone(_by_name(root, "ModuleScript", "Boot"))
            self.assertIsNotNone(_by_name(root, "ModuleScript", "Pickaxe"))
            main = _by_name(root, "Script", "Main")
            self.assertIsNotNone(main)
            assert main is not None
            self.assertIn('WaitForChild("Boot")', _value(main, "Source") or "")


if __name__ == "__main__":
    unittest.main()
