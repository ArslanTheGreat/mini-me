"""v58 Abyssal Forge contract: ocean, volcano, gear, NPCs, tier meshes and HUD wiring."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
SERVER = PROJECT / "src" / "server"
CLIENT = PROJECT / "src" / "client"
SHARED = PROJECT / "src" / "shared"
TESTS = PROJECT / "tests"
SPECS = PROJECT / "assets" / "specs"
ORIGINAL = PROJECT / "assets" / "original" / "pickaxes"


class AbyssalForgeV58Tests(unittest.TestCase):
    def test_build_version_and_modules_exist(self) -> None:
        configs = (SHARED / "Configs.luau").read_text(encoding="utf-8")
        self.assertIn("buildVersion = 60", configs)
        for path in (
            SHARED / "Abyss.luau",
            SERVER / "AbyssWorld.luau",
            SERVER / "Survival.luau",
            SERVER / "RegionNPCs.luau",
            SERVER / "CompanionMiners.luau",
            CLIENT / "AbyssHUD.luau",
            CLIENT / "AbyssAtmosphere.luau",
            TESTS / "Abyss.spec.luau",
            SPECS / "abyss.md",
            SPECS / "pickaxe_starter_and_tiers.md",
        ):
            self.assertTrue(path.is_file(), str(path))

    def test_abyss_data_has_six_bands_and_all_seams(self) -> None:
        text = (SHARED / "Abyss.luau").read_text(encoding="utf-8")
        for needle in (
            "Sunlit Reef Pearl",
            "Kelp Amber",
            "Twilight Aquamarine",
            "Ruin Garnet",
            "Trench Sapphire",
            "Abyssal Opal",
            "Ignis Ruby",
            "Magma Heart Diamond",
            "Obsidian Shard",
            "local VOLCANO",
            "x = 1650",
            "z = -1500",
            "function Abyss.validate",
        ):
            self.assertIn(needle, text)
        self.assertEqual(text.count("oxygenScale ="), 6)
        self.assertEqual(text.count("minY = -"), 6)
        self.assertIn("function Abyss.next_gear", text)
        self.assertIn("if current >= #GEAR - 1", text)

    def test_boot_owns_the_new_world_and_survival(self) -> None:
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        for needle in (
            'require(script.Parent:WaitForChild("AbyssWorld"))',
            'require(script.Parent:WaitForChild("Survival"))',
            'require(script.Parent:WaitForChild("CompanionMiners"))',
            'require(script.Parent:WaitForChild("RegionNPCs"))',
            "AbyssWorld.build",
            "AbyssMarineSeams",
            "AbyssIgnisSeams",
            "Survival.start",
            "CompanionMiners.start",
            "RegionNPCs.start",
            'action == "SummonCompanion"',
            "buy_dive_gear",
            "state.diveGear",
            "state.marine",
            "state.ignis",
        ):
            self.assertIn(needle, boot)
        # The retired shallow floor must not remain the only ocean.
        world = (SERVER / "AbyssWorld.luau").read_text(encoding="utf-8")
        for needle in (
            "AbyssalSeabed",
            "FillBlock",
            "zone_shelf",
            "MarineSeamShelf",
            "IgnisSeamShelf",
            "ForgeStair_",
            "ForgeShelf",
            "StairApproach",
            "near(player, at, 40)",
        ):
            self.assertIn(needle, world)
        # A function must be declared before its first call in Luau. The central loop
        # must own the one landmark call; the per-zone builders must not add duplicates.
        self.assertLess(world.index("local function zone_shelf"), world.index("local function build_zone_landmark"))
        self.assertEqual(world.count("build_zone_landmark("), 2)
        self.assertIn("ForgeDockDeck", world)
        self.assertNotIn("built.forgeDock", world)
        self.assertIn("root:GetDescendants()", world)
        self.assertIn("seated.Parent:GetAttribute(\"VehicleId\")", (SERVER / "Survival.luau").read_text(encoding="utf-8"))
        self.assertIn("hullSafe", (SERVER / "Survival.luau").read_text(encoding="utf-8"))
        self.assertIn("Motor6D", (SERVER / "RegionNPCs.luau").read_text(encoding="utf-8"))
        self.assertIn("quick_summon = VehicleBay.quick_summon", (SERVER / "VehicleBay.luau").read_text(encoding="utf-8"))

    def test_pickaxe_registry_has_five_original_tiers(self) -> None:
        registry = (SHARED / "OriginalAssets.luau").read_text(encoding="utf-8")
        for key, asset in (
            ("PickaxeStarter", 112462126218777),
            ("PickaxeSteel", 112833353546588),
            ("PickaxeTitanium", 119901978414738),
            ("PickaxeObsidian", 116762893361962),
            ("PickaxeVoid", 113387822927740),
        ):
            self.assertIn(f'key = "{key}"', registry)
            self.assertIn(f"assetId = {asset}", registry)
        text = (SERVER / "Pickaxe.luau").read_text(encoding="utf-8")
        for needle in (
            "MODEL_LENGTH = 3.9",
            "PickaxeTierId",
            "MeshPartCount",
            "body:ScaleTo",
            "WeldConstraint",
            "Headless/asset-failure fallback",
            "parts[1].Name = \"Head\"",
        ):
            self.assertIn(needle, text)

    def test_vehicle_auto_replace_and_http_shape(self) -> None:
        text = (SERVER / "VehicleBay.luau").read_text(encoding="utf-8")
        self.assertNotIn("already out", text)
        self.assertIn("auto-replace", text)
        self.assertIn("existing.model:Destroy()", text)
        self.assertIn("SPAWN_COOLDOWN = 0.5", text)
        self.assertIn("spawned[player] = nil", text)
        # The server action must expose the function it calls; source presence alone is
        # not enough because the returned module table is the real runtime contract.
        self.assertIn("quick_summon = VehicleBay.quick_summon", text)

    def test_persistence_schema_five_and_codex(self) -> None:
        text = (SHARED / "Persistence.luau").read_text(encoding="utf-8")
        for needle in (
            "schemaVersion = 5",
            "diveGear: number",
            "marine: { [string]: boolean }",
            "ignis: { [string]: boolean }",
            "Abyss.is_marine_gem",
            "Abyss.is_ignis_gem",
        ):
            self.assertIn(needle, text)

    def test_hud_and_atmosphere_are_wired(self) -> None:
        main = (CLIENT / "Main.client.luau").read_text(encoding="utf-8")
        self.assertIn('WaitForChild("AbyssHUD")', main)
        self.assertIn("AbyssHUD.start()", main)
        self.assertIn('WaitForChild("AbyssAtmosphere")', main)
        self.assertIn("AbyssAtmosphere.start()", main)
        hud = (CLIENT / "AbyssHUD.luau").read_text(encoding="utf-8")
        for needle in (
            "Oxygen",
            "PressureRating",
            "AbyssZoneName",
            "SummonCompanion",
            "TOOL WHEEL",
            "DEPTH MAP",
            "Heat",
        ):
            self.assertIn(needle, hud)

    def test_generated_pickaxe_files_are_present(self) -> None:
        manifest = ORIGINAL / "manifest.json"
        self.assertTrue(manifest.is_file(), str(manifest))
        data = json.loads(manifest.read_text(encoding="utf-8"))
        self.assertEqual(len(data["tiers"]), 5)
        for item in data["tiers"].values():
            self.assertTrue((ORIGINAL / item["glb"]).is_file(), item["glb"])
            self.assertTrue(item["triangles"] > 200)
        readme = (PROJECT / "README.md").read_text(encoding="utf-8")
        self.assertIn("v58", readme)
        self.assertIn("Abyssal Forge", readme)

    def test_progress_feed_lists_the_abyss(self) -> None:
        progress = json.loads((PROJECT / "progress.json").read_text(encoding="utf-8"))
        self.assertEqual(progress["build_version"], 60)
        joined = " ".join(entry["title"] + " " + entry["detail"] for entry in progress["features"])
        self.assertIn("Abyssal Forge", joined)
        self.assertIn("Volcano", joined)


if __name__ == "__main__":
    unittest.main()
