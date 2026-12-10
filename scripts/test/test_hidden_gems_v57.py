"""v57 contract checks for the seven-island Glasswater Archipelago."""

from __future__ import annotations

import json
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
SERVER = PROJECT / "src" / "server"
SHARED = PROJECT / "src" / "shared"
SPECS = PROJECT / "assets" / "specs"
DOCS = ROOT / "docs"


class V57ArchipelagoTests(unittest.TestCase):
    def test_seven_full_size_islands_are_disconnected(self) -> None:
        layout = (SHARED / "ArchipelagoLayout.luau").read_text(encoding="utf-8")
        archipelago = (SERVER / "Archipelago.luau").read_text(encoding="utf-8")
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        wilds = (SERVER / "Wilds.luau").read_text(encoding="utf-8")
        for needle in (
            "local ISLAND_RADIUS = 430",
            "local RING = 1440",
            "local SKY_RADIUS = 430",
            "local SKY_TOP = 330",
            "local SCALES",
            "ArchipelagoLayout.content_scale",
            "Skyreach must be as large as a land island",
            "local WATER_BOUNDS = 1990",
            "expected 7 islands",
            "only %.1f studs of water",
            "Skyreach is too low to read as a sky island",
            "function ArchipelagoLayout.place",
        ):
            self.assertIn(needle, layout)
        for needle in (
            '"Island_" .. id',
            "IslandCount",
            "BiomeCount",
            "build_cairn",
            "WayfarersGate",
            "build_high_tor",
            "SkyreachFalls",
            "FerryFloat_",
            "Headland_",
            "_Skerry_",
            "_Beach",
            "LakeWater",
            "ReefBoardwalk",
            "ReefDome",
            "tiled_floor",
            "Seafloor",
            "GroundDetail",
            "MeadowHerd",
            "MEADOW HERD",
        ):
            self.assertIn(needle, archipelago)
        self.assertIn("pcall(Archipelago.build", boot)
        self.assertIn("Archipelago.presentation()", boot)
        self.assertIn("builders = {", wilds)
        # The old connected ground must not be mounted by the v57 builder.
        self.assertNotIn("build_ground(wilds", archipelago)

    def test_six_vehicles_include_the_level_one_ferry(self) -> None:
        vehicles = (SHARED / "Vehicles.luau").read_text(encoding="utf-8")
        bay = (SERVER / "VehicleBay.luau").read_text(encoding="utf-8")
        for needle in (
            "Tideferry",
            'mode = "water"',
            'mode = "air"',
            "unlockLevel = 1",
            "seats = 4",
            "AirControl.cruiseOffset",
            "local WATER = Layout.water()",
        ):
            self.assertIn(needle, vehicles)
        for needle in (
            "ArchipelagoLayout",
            "Layout.outposts()",
            'spec.mode == "water" or spec.mode == "sub"',
            "PassengerSeat_",
            'BoardPrompt_',
            "surface + 1.6",
            "radial.Unit * 38",
            "NoCollisionConstraint",
            "EngineSkiff",
            "FerrySail",
            "HiddenGemsVehicleInput",
            "entry.climb",
            "AirControl.clamp_climb",
            "AirControl.board_range",
            "AirControl.target_y",
        ):
            self.assertIn(needle, bay)

    def test_legacy_guide_content_maps_onto_the_islands(self) -> None:
        layout = (SHARED / "ArchipelagoLayout.luau").read_text(encoding="utf-8")
        living = (SERVER / "LivingWorld.luau").read_text(encoding="utf-8")
        wildlife = (SERVER / "Wildlife.luau").read_text(encoding="utf-8")
        for needle in (
            '["Gateway Meadow"] = { x = 0, z = 100, scale = SCALES.meadow }',
            "scale = SCALES.meadow",
            "local SCALES: { [string]: number }",
            "content_scale",
            "ArchipelagoLayout.landmarks",
            '"Glasswater Deeps"',
            '"Skyreach"',
            "point.y < -20 then -14",
        ):
            self.assertIn(needle, layout)
        for needle in (
            'require(Shared:WaitForChild("ArchipelagoLayout"))',
            "placed(",
            "placed(entry.biome, entry.position)",
            "placed(def.biome, def.center)",
            "placed(site.biome, site.position)",
            "placed(npc.biome, npc.position)",
        ):
            self.assertIn(needle, living)
        self.assertIn("Layout.place", wildlife)
        self.assertIn("species.biome", wildlife)

    def test_ocean_sky_lighting_and_presentation(self) -> None:
        archipelago = (SERVER / "Archipelago.luau").read_text(encoding="utf-8")
        project = (PROJECT / "default.project.json").read_text(encoding="utf-8")
        for needle in (
            "terrain:FillBlock",
            "Vector3.new(width, 16, depth)",
            "WaterWaveSize",
            "ShoreFoam",
            "SkyreachFalls",
            "Clouds",
            "SunRaysEffect",
            "DepthOfFieldEffect",
            "BloomEffect",
            "bloom.Intensity = 0.75",
            "color.Saturation = 0.2",
        ):
            self.assertIn(needle, archipelago)
        self.assertIn('"Technology": "Future"', project)
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        self.assertIn("Archipelago.presentation()", boot)
        self.assertNotIn("bloom.Intensity = 0.55", boot)
        self.assertNotIn("colorCorrection.TintColor = Color3.fromRGB(224, 236, 255)", boot)

    def test_air_control_and_ground_cover_have_client_and_server_halves(self) -> None:
        client = (PROJECT / "src" / "client" / "VehicleControls.luau").read_text(encoding="utf-8")
        main = (PROJECT / "src" / "client" / "Main.client.luau").read_text(encoding="utf-8")
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        for needle in ("Enum.KeyCode.Space", "Enum.KeyCode.LeftShift", "FireServer(value)", "DriveSeat"):
            self.assertIn(needle, client)
        self.assertIn("VehicleControls.start()", main)
        for needle in ("Outcrop_", "HitFlash", "HostRock"):
            self.assertIn(needle, boot)

    def test_original_tideferry_mesh_is_authored_uploaded_and_fallback_safe(self) -> None:
        spec = (SPECS / "tideferry.md").read_text(encoding="utf-8")
        registry = (SHARED / "OriginalAssets.luau").read_text(encoding="utf-8")
        bay = (SERVER / "VehicleBay.luau").read_text(encoding="utf-8")
        diagnose = (ROOT / "scripts" / "roblox" / "diagnose.luau").read_text(encoding="utf-8")
        source = PROJECT / "assets" / "original" / "tideferry"
        preview = source / "tideferry-preview.png"
        blend = source / "tideferry.blend"
        glb = source / "tideferry.glb"
        upload = source / "upload.json"
        for name in ("Hero view", "Turnaround view", "Exploded structural view", "Seven-point numerical build", "Conflict rule"):
            self.assertIn(name, spec)
        self.assertIn("110614759292387", registry)
        self.assertIn("targetSize = 15.8", registry)
        for needle in (
            "load_original_ferry",
            "attach_original_ferry",
            "InsertService:LoadAsset(spec.assetId)",
            "TideferryMeshLoaded",
            "PrimitiveFallback",
            "FERRY_PRIMITIVES",
            "Massless = true",
            "WeldConstraint",
        ):
            self.assertIn(needle, bay)
        self.assertIn("original Tideferry mesh loads", diagnose)
        self.assertTrue(preview.is_file() and preview.stat().st_size > 10_000)
        self.assertTrue((source / "tideferry-front.png").is_file())
        self.assertTrue((source / "tideferry-side.png").is_file())
        self.assertTrue((source / "tideferry-top.png").is_file())
        self.assertTrue(blend.is_file() and blend.stat().st_size > 100_000)
        self.assertTrue(glb.is_file() and glb.stat().st_size > 10_000)
        raw = glb.read_bytes()
        self.assertEqual(raw[:4], b"glTF")
        _magic, _version, _length = struct.unpack("<III", raw[:12])
        json_length, json_type = struct.unpack("<II", raw[12:20])
        self.assertEqual(json_type, 0x4E4F534A)
        document = json.loads(raw[20 : 20 + json_length])
        primitives = document["meshes"][0]["primitives"]
        self.assertEqual(len(primitives), 13)
        self.assertEqual(len(document["materials"]), 13)
        triangles = sum(document["accessors"][part["indices"]]["count"] // 3 for part in primitives)
        self.assertEqual(triangles, 892)
        bounds = []
        for part in primitives:
            accessor = document["accessors"][part["attributes"]["POSITION"]]
            if "min" in accessor and "max" in accessor:
                bounds.append((accessor["min"], accessor["max"]))
        self.assertTrue(bounds)
        self.assertAlmostEqual(max(hi[2] - lo[2] for lo, hi in bounds), 15.825, places=2)
        metadata = json.loads(upload.read_text(encoding="utf-8"))
        self.assertEqual(metadata["asset_id"], 110614759292387)
        self.assertEqual(metadata["moderation_state"], "Approved")

    def test_abyss_vein_positions_are_vectors(self) -> None:
        # The Abyss data tables carry {x, y, z}. A table reached make_deposit once and
        # stopped the whole Abyssal Forge build, so both sides must convert.
        abyss = (SERVER / "AbyssWorld.luau").read_text(encoding="utf-8")
        self.assertIn("at = Vector3.new(at.x, at.y, at.z)", abyss)
        self.assertIn("local at = Vector3.new(point.x, point.y, point.z)", abyss)
        self.assertNotIn("at = at,", abyss)
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        self.assertIn('typeof(spec.at) == "Vector3"', boot)

    def test_docs_and_version_match_v57(self) -> None:
        doc = (DOCS / "frontier.md").read_text(encoding="utf-8")
        spec = (SPECS / "frontier.md").read_text(encoding="utf-8")
        for text in (doc, spec):
            self.assertIn("Hero view", text)
            self.assertIn("Turnaround view", text)
            self.assertIn("Exploded structural view", text)
            self.assertIn("3,980", text)
            self.assertIn("Glasswater Deeps", text)
            self.assertIn("seven", text.lower())
        progress = json.loads((PROJECT / "progress.json").read_text(encoding="utf-8"))
        self.assertEqual(progress["build_version"], 59)


if __name__ == "__main__":
    unittest.main()
