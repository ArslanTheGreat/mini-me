"""v54 contract checks for the enlarged frontier, travel modes, wildlife and audio."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
SERVER = PROJECT / "src" / "server"
CLIENT = PROJECT / "src" / "client"
SHARED = PROJECT / "src" / "shared"
SPECS = PROJECT / "assets" / "specs"
DOCS = ROOT / "docs"


class V54FrontierTests(unittest.TestCase):
    def test_frontier_is_a_connected_land_water_sky_world(self) -> None:
        wilds = (SERVER / "Wilds.luau").read_text(encoding="utf-8")
        layout = (SHARED / "WildsLayout.luau").read_text(encoding="utf-8")
        sky = (SHARED / "SkyLayout.luau").read_text(encoding="utf-8")
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        for needle in (
            "WildsGroundWest",
            "Vector3.new(740, 2.1, 720)",
            "terrain:FillBlock",
            "CFrame.new(345, -11.925, 610)",
            "Vector3.new(170, 24.15, 140)",
            "0.32 + index * 0.0008",
            "ForestBirds",
            "FrontierSizeX",
            "FrontierSizeZ",
            "TravelModes",
            "SkyLiftUp",
            "SkyLiftDown",
            "GLASSWATER DEEPS",
            "SKYREACH",
            "MOSSBACK HIGHLANDS",
            "ASHEN REACH",
            "SkyLayout.validate",
            "Vector3.new(3, 15, 3)",
            "Vector3.new(345, -10.5, z)",
            "PineBirds",
            "LakeWater",
            "MossbackWind",
            "SkyLayout.veins",
        ):
            self.assertIn(needle, wilds)
        for needle in ("FrontierTrail_%02d", "for index = 1, 11 do", "MossbackBranch_02", "GlasswaterBranch_01", "GlasswaterDock"):
            self.assertIn(needle, layout)
        for needle in ("SkyBridgeEast", "SkyIslandHigh", "SkyPineWest", "airOnly = true", "SkySeamEast", "SkyreachHigh", "SkyLayout.outposts", "mantaCruiseY"):
            self.assertIn(needle, sky)
        self.assertIn('world:SetAttribute("WildsBiomes"', boot)

    def test_five_vehicles_cover_land_water_and_air(self) -> None:
        vehicles = (SHARED / "Vehicles.luau").read_text(encoding="utf-8")
        bay = (SERVER / "VehicleBay.luau").read_text(encoding="utf-8")
        for needle in (
            "Glasswing Sub",
            "Sky Manta",
            'mode = "land"',
            'mode = "hover"',
            'mode = "sub"',
            'mode = "air"',
            "depth = -14",
            "cruiseY = SkyLayout.mantaCruiseY(),",
        ):
            self.assertIn(needle, vehicles)
        for needle in (
            "SetNetworkOwner(nil)",
            "NoCollisionConstraint",
            "EngineSub",
            "EngineSky",
            "OUTPOSTS",
            "Glasswater Deeps",
            "Skyreach Dock",
            "Skyreach High",
            "SkyLayout.outposts",
            "Vector3.new(284, 0.55, 604)",
            "BoardPrompt",
            "MaxActivationDistance = 24",
            "WildsLayout.water",
            "floor.Position.Y + 7",
            "Vehicles.bounds",
            "spec.mode == \"sub\"",
            "spec.mode == \"air\"",
        ):
            self.assertIn(needle, bay)

    def test_wildlife_is_built_and_started_server_side(self) -> None:
        shared = (SHARED / "Wildlife.luau").read_text(encoding="utf-8")
        server = (SERVER / "Wildlife.luau").read_text(encoding="utf-8")
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        for needle in (
            "meadow_hopper",
            "pine_stag",
            "lake_glimmer",
            "reef_ray",
            "sky_ray",
            "emberling",
            "Wildlife.orbit",
        ):
            self.assertIn(needle, shared)
        self.assertIn("RunService.Heartbeat", server)
        self.assertIn("SpeciesId", server)
        self.assertIn("Wildlife.build", boot)
        self.assertIn("Wildlife.start()", boot)
        self.assertIn("WildlifeCount", boot)

    def test_audio_has_creature_engine_and_biome_cues(self) -> None:
        sound = (SHARED / "SoundAssets.luau").read_text(encoding="utf-8")
        sfx = (SHARED / "Sfx.luau").read_text(encoding="utf-8")
        for cue in (
            "CreatureChirp",
            "CreatureLow",
            "Wingbeat",
            "WaterLap",
            "SkyWind",
            "EngineBuggy",
            "EngineSkiff",
            "EngineRig",
            "EngineSub",
            "EngineSky",
            "SkyLift",
            "ReefPulse",
            "CinderBreath",
            "ForestBirds",
            "CanyonWind",
            "FrostWind",
        ):
            self.assertIn(cue, sound)
        self.assertIn("loop", sound)
        self.assertIn("Looped", sfx)
        self.assertIn("rbxasset://sounds/", sound)

    def test_frontier_docs_and_spec_are_present(self) -> None:
        doc = (DOCS / "frontier.md").read_text(encoding="utf-8")
        spec = (SPECS / "frontier.md").read_text(encoding="utf-8")
        for text in (doc, spec):
            self.assertIn("Hero view", text)
            self.assertIn("Turnaround view", text)
            self.assertIn("Exploded structural view", text)
        self.assertIn("960", spec)
        self.assertIn("Glasswater Deeps", spec)
        progress = json.loads((PROJECT / "progress.json").read_text(encoding="utf-8"))
        self.assertEqual(progress["build_version"], 56)


if __name__ == "__main__":
    unittest.main()
