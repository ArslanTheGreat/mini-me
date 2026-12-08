"""v55 Living World contract checks for discoveries, wayfarers, mythicals and HUD wiring."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
SHARED = PROJECT / "src" / "shared"
SERVER = PROJECT / "src" / "server"
CLIENT = PROJECT / "src" / "client"
TESTS = PROJECT / "tests"
DOCS = ROOT / "docs"
SPECS = PROJECT / "assets" / "specs"


class LivingWorldV55Tests(unittest.TestCase):
    def test_build_version_and_new_modules_exist(self) -> None:
        configs = (SHARED / "Configs.luau").read_text(encoding="utf-8")
        self.assertIn("buildVersion = 56", configs)
        for path in (
            SHARED / "Discoveries.luau",
            SHARED / "Mythicals.luau",
            SHARED / "Wayfarers.luau",
            SERVER / "LivingWorld.luau",
            CLIENT / "FieldGuide.luau",
            CLIENT / "MiningRhythm.luau",
            TESTS / "LivingWorld.spec.luau",
            DOCS / "living-world.md",
            SPECS / "living-world.md",
        ):
            self.assertTrue(path.exists(), str(path))

    def test_discovery_catalogue_is_large_and_covers_every_biome(self) -> None:
        text = (SHARED / "Discoveries.luau").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r'\t\tkind = "', text)), 28)
        self.assertEqual(text.count("marker = true"), 22)
        self.assertEqual(text.count("marker = false"), 6)
        self.assertEqual(len(re.findall(r'\t\{ id = "echo_', text)), 18)
        for biome in (
            "Gateway Meadow",
            "Whispering Pines",
            "Sunken Lake",
            "Redstone Canyon",
            "Frost Ridge",
            "Ashen Reach",
            "Mossback Highlands",
            "Glasswater Deeps",
            "Skyreach",
            "Cinder Descent",
        ):
            self.assertIn(f'biome = "{biome}"', text)
        for kind in ("landmark", "lore", "secret", "npc", "mythical"):
            self.assertIn(f'kind = "{kind}"', text)
        self.assertIn("function Discoveries.progress", text)
        self.assertIn("targetIds: { string }?", text)
        self.assertIn("markersOnly", text)
        self.assertIn("function Discoveries.validate", text)

    def test_wayfarers_have_branching_quests_and_server_owned_rewards(self) -> None:
        text = (SHARED / "Wayfarers.luau").read_text(encoding="utf-8")
        for name in ("Orin", "Nia", "Vael"):
            self.assertIn(f'name = "{name}"', text)
        for quest in ("chart_the_landmarks", "read_the_reef", "witness_the_mythical"):
            self.assertIn(f'id = "{quest}"', text)
        for reward in ("reward = 160", "reward = 200", "reward = 220"):
            self.assertIn(reward, text)
        self.assertIn('targetIds = { "wayfarers_gate", "whispering_shrine", "sunken_dock", "redstone_arch", "sky_dock" }', text)
        self.assertIn("math.min(done, npc.quest.goal)", text)
        self.assertIn("Wayfarers.node_for", text)
        self.assertIn("Wayfarers.progress", text)
        self.assertIn('action = "accept"', text)
        self.assertIn('action = "complete"', text)
        self.assertIn("function Wayfarers.validate", text)

        server = (SERVER / "LivingWorld.luau").read_text(encoding="utf-8")
        for needle in (
            "LivingWorld.talk",
            "DialogueChoice",
            "quest_ready",
            "state.quests[npc.id] = \"done\"",
            "state.gems += npc.quest.reward",
            "send_node",
            "ProximityPrompt",
            "MaxActivationDistance = 16",
            "distance_to(root, Vector3.new(npc.position.x, npc.position.y, npc.position.z)) > 32",
            'if quest_ready(state, npc) then "ready" else choice.next',
        ):
            self.assertIn(needle, server)
        # The model must pivot at the feet. A head-primary model would sink on idle.
        self.assertIn("model.PrimaryPart = basePart", server)
        self.assertIn("basePart.PivotOffset = CFrame.new(0, -0.1, 0)", server)
        self.assertIn("body.PivotOffset = CFrame.new(0, -2.9 * s, 0)", server)
        wayfarer = server.split("local function build_wayfarer", 1)[1].split("local function build_marker", 1)[0]
        self.assertNotIn("model.PrimaryPart = head", wayfarer)

    def test_mythicals_are_unique_server_built_models_with_orbits(self) -> None:
        text = (SHARED / "Mythicals.luau").read_text(encoding="utf-8")
        for name in ("Aurora", "Tidecrown", "Aetherwing"):
            self.assertIn(name, text)
        for kind in ('"stag"', '"serpent"', '"skywhale"'):
            self.assertIn(f"kind = {kind}", text)
        self.assertIn("function Mythicals.orbit", text)
        self.assertIn("function Mythicals.heading", text)
        self.assertIn("function Mythicals.validate", text)

        server = (SERVER / "LivingWorld.luau").read_text(encoding="utf-8")
        for needle in (
            "build_stag",
            "build_serpent",
            "build_skywhale",
            "MythicalGlow",
            "Mythicals.orbit",
            "sightRadius",
            "ParticleEmitter",
        ):
            self.assertIn(needle, server)

    def test_endless_echo_loop_and_resonance_are_wired(self) -> None:
        server = (SERVER / "LivingWorld.luau").read_text(encoding="utf-8")
        for needle in (
            "local ECHO_COOLDOWN = 240",
            "ECHO_COUNT = 18",
            "award_echo",
            "state.echoes += 1",
            "EchoEvent",
        ):
            self.assertIn(needle, server)
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        for needle in (
            "state.mineChain = Mining.chain_step",
            "Mining.chain_bonus(state.mineChain)",
            'player:SetAttribute("MineChain"',
            "RunService:IsRunning()",
            "state.mineChain == 0 then",
            "local function watch_chains()",
            "now - state.lastStrikeAt > Mining.chainWindow",
            "task.spawn(watch_chains)",
        ):
            self.assertIn(needle, boot)
        self.assertNotIn('if game.JobId ~= "" then', boot)
        self.assertIn("RunService:IsRunning()", server)

        mining = (SHARED / "Mining.luau").read_text(encoding="utf-8")
        self.assertIn("Mining.chainWindow = 1.6", mining)
        self.assertIn("function Mining.chain_step", mining)
        self.assertIn("function Mining.chain_bonus", mining)
        client = (CLIENT / "MiningRhythm.luau").read_text(encoding="utf-8")
        self.assertIn("RESONANCE", client)
        self.assertIn("for index = 1, 9 do", client)

    def test_field_guide_and_dialogue_ui_are_wired(self) -> None:
        client = (CLIENT / "FieldGuide.luau").read_text(encoding="utf-8")
        for needle in (
            "FieldGuideButton",
            "GuideModal",
            "WayfarerDialogue",
            "DiscoveryEvent",
            "DialogueEvent",
            "QuestData",
            "EchoEvent",
            "CodexIds",
            "WAYFARER QUESTS",
            "MYTHICAL SIGHTINGS",
            "modal.Active = true",
            "task.defer(function()",
        ):
            self.assertIn(needle, client)
        self.assertIn("closeButton.Activated:Connect(function()\n\tset_open(false)\nend)", client)
        main = (CLIENT / "Main.client.luau").read_text(encoding="utf-8")
        self.assertIn('WaitForChild("FieldGuide")', main)
        self.assertIn('WaitForChild("MiningRhythm")', main)
        self.assertIn("FieldGuide.start()", main)
        self.assertIn("MiningRhythm.start()", main)

    def test_schema_three_persists_guide_quests_and_echoes(self) -> None:
        text = (SHARED / "Persistence.luau").read_text(encoding="utf-8")
        for field in ("codex", "quests", "echoes"):
            self.assertIn(f"{field} =", text)
        self.assertIn("schemaVersion = 4", text)
        self.assertIn("Discoveries.by_id", text)
        self.assertIn("Wayfarers.by_id", text)
        self.assertIn("snapshot", text)
        spec = (TESTS / "Persistence.spec.luau").read_text(encoding="utf-8")
        self.assertIn("codex", spec)
        self.assertIn("echo count is floored", spec)

    def test_boot_starts_and_unbinds_the_living_world(self) -> None:
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        for needle in (
            'WaitForChild("LivingWorld")',
            "LivingWorld.start",
            "LivingWorld.bind(player, state)",
            "LivingWorld.unbind(player)",
            "actionRemote :: RemoteEvent",
            "codex = values.codex",
            "quests = values.quests",
            "echoes = values.echoes",
            "mineChain",
        ):
            self.assertIn(needle, boot)

    def test_docs_and_progress_claim_only_what_is_built(self) -> None:
        doc = (DOCS / "living-world.md").read_text(encoding="utf-8")
        spec = (SPECS / "living-world.md").read_text(encoding="utf-8")
        for text in (doc, spec):
            self.assertIn("Hero view", text)
            self.assertIn("Turnaround view", text)
            self.assertIn("Exploded structural view", text)
        self.assertIn("28", doc)
        self.assertIn("240-second", doc)
        self.assertIn("YouTube", doc)
        self.assertIn("TikTok", doc)
        progress = json.loads((PROJECT / "progress.json").read_text(encoding="utf-8"))
        self.assertEqual(progress["build_version"], 56)
        self.assertEqual(progress["place_version"], 64)
        self.assertTrue(any(feature["title"] == "Living World" for feature in progress["features"]))
        self.assertTrue(any("v56 is live as place version 64" in note for note in progress["not_proven"]))
        readme = (PROJECT / "README.md").read_text(encoding="utf-8")
        self.assertIn("Version 56", readme)
        self.assertIn("Field Guide", readme)


if __name__ == "__main__":
    unittest.main()
