"""v53 contract checks for the Cinder Descent, cards, tools, vehicles and authored specs."""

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


class V53ContractTests(unittest.TestCase):
    def test_build_and_default_project_are_the_v53_shape(self) -> None:
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        configs = (SHARED / "Configs.luau").read_text(encoding="utf-8")
        self.assertIn("buildVersion = 60", configs)
        self.assertIn("local BUILD_VERSION = Configs.buildVersion", boot)
        for needle in (
            'require(script.Parent:WaitForChild("CinderCore"))',
            'require(script.Parent:WaitForChild("ToolFactory"))',
            'require(script.Parent:WaitForChild("VehicleBay"))',
            "build_deep_gate(world)",
            "VehicleBay.start()",
            "CinderCore.build",
            "SetAttribute(\"CardData\"",
            "SetAttribute(\"DeckData\"",
            "HiddenGemsAction",
            "handle_action",
            "utility_ready",
            "ToolCatalog.cooldown",
            "distance_to_part",
            "task.delay(profile.duration",
        ):
            self.assertIn(needle, boot)
        project = json.loads((PROJECT / "default.project.json").read_text(encoding="utf-8"))
        workspace = project["tree"]["Workspace"]["$properties"]
        self.assertTrue(workspace["StreamingEnabled"])
        self.assertGreaterEqual(workspace["StreamingTargetRadius"], 512)

    def test_cinder_has_three_ordered_tiers_and_six_spots_each(self) -> None:
        deepworks = (SHARED / "Deepworks.luau").read_text(encoding="utf-8")
        self.assertEqual(deepworks.count("veinSpots = {"), 3)
        self.assertEqual(deepworks.count("anchors = {"), 3)
        self.assertIn("y = -40", deepworks)
        self.assertIn("y = -300", deepworks)
        self.assertIn("y = -800", deepworks)
        self.assertIn("function Deepworks.depth_level", deepworks)
        cinder = (SERVER / "CinderCore.luau").read_text(encoding="utf-8")
        self.assertIn('model.Name = "DeepLift_" .. lift.fromTier .. "_" .. lift.toTier', cinder)
        self.assertIn("Build = {", cinder)
        self.assertIn("heatZones", cinder)

    def test_card_state_and_deck_gateway_are_server_owned(self) -> None:
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        for needle in (
            'action == "SetDeck"',
            'action == "UpgradeCard"',
            'action == "FuseCard"',
            'action == "UseActive"',
            "Cards.validate_deck",
            "Cards.can_upgrade",
            "Cards.can_fuse",
            "state.gems -= cost",
            "state.lastAction",
        ):
            self.assertIn(needle, boot)
        deck = (CLIENT / "CardDeck.luau").read_text(encoding="utf-8")
        self.assertIn("ViewportFrame", deck)
        self.assertIn("HiddenGemsAction", deck)
        self.assertNotIn("FireAllClients", deck)

    def test_tool_and_vehicle_factories_cover_the_spec(self) -> None:
        factory = (SERVER / "ToolFactory.luau").read_text(encoding="utf-8")
        for tool_id in ("drill", "scanner", "charge", "grapple", "lantern", "flare"):
            self.assertIn(f"{tool_id} = {tool_id}", factory)
        catalog = (SHARED / "ToolCatalog.luau").read_text(encoding="utf-8")
        self.assertEqual(catalog.count("name = "), 5 + 6)
        vehicles = (SERVER / "VehicleBay.luau").read_text(encoding="utf-8")
        blueprints = (SHARED / "Vehicles.luau").read_text(encoding="utf-8")
        self.assertIn("local VehicleBay = {}", vehicles)
        self.assertIn("MinLength = 0.2", vehicles)
        self.assertIn("local rest = math.max(0.2, spec.clearance - 0.8)", vehicles)
        self.assertIn("MaxLength = rest + 0.4", vehicles)
        self.assertNotIn("UpperLimit", vehicles)
        self.assertIn("at += Vector3.new(0, 0.55, 0)", vehicles)
        self.assertIn("item.CFrame = CFrame.new(chassis.Position + position)", vehicles)
        self.assertIn("PassengerSeat", vehicles)
        self.assertIn("NoCollisionConstraint", vehicles)
        self.assertIn("chassis:SetNetworkOwner(nil)", vehicles)
        self.assertIn("wheelOffsets", vehicles)
        self.assertIn("spec.clearance", vehicles)
        self.assertIn("spec.height", vehicles)
        self.assertIn("unlockLevel = 1", blueprints)
        self.assertIn("unlockLevel = 4", blueprints)
        self.assertIn("unlockLevel = 7", blueprints)
        # v58 adds the deep-shelf bathysphere at level eight; it is a supported vehicle
        # now, so the old "no hidden eighth tier" guard becomes a positive contract.
        self.assertIn("unlockLevel = 8", blueprints)
        self.assertIn('name = "Abyssal Bathysphere"', blueprints)
        self.assertIn('name = "Dune Buggy"', blueprints)
        self.assertIn('name = "Harbour Skiff"', blueprints)
        self.assertIn('name = "Core Rig"', blueprints)

    def test_cards_reach_level_100_and_apply_passives_and_actives(self) -> None:
        cards = (SHARED / "Cards.luau").read_text(encoding="utf-8")
        self.assertIn("local MAX_LEVEL = 100", cards)
        self.assertIn('"Transcendent"', cards)
        self.assertIn("instanceId", cards)
        self.assertIn("Cards.active_profile", cards)
        self.assertIn("mica.seam", cards)
        self.assertIn("auric.sun", cards)
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        self.assertIn("active_profile(state)", boot)
        self.assertIn('SetAttribute("DropBonus"', boot)
        self.assertIn('SetAttribute("LuckBonus"', boot)
        self.assertIn('SetAttribute("SpeedBonus"', boot)
        self.assertIn("Mining.next_rarity", boot)
        mining = (SHARED / "Mining.luau").read_text(encoding="utf-8")
        self.assertIn("DEEP_WEIGHTS", mining)
        self.assertIn("Mining.roll_deep_rarity", mining)
        self.assertIn("Mining.roll_deep_rarity", boot)
        feedback = (CLIENT / "HitFeedback.luau").read_text(encoding="utf-8")
        # Camera hold and shake now live in one owner, ActionCamera; HitFeedback keeps the
        # flash and the impact glyph and passes the Juice numbers to that owner.
        self.assertIn("ActionCamera.hitstop", feedback)
        self.assertIn("ActionCamera.shake", feedback)
        self.assertIn("Juice.shake(power, rarity)", feedback)
        deck = (CLIENT / "CardDeck.luau").read_text(encoding="utf-8")
        self.assertIn('FireServer("UseActive"', deck)
        self.assertIn("Cards.display_rarity", deck)
        self.assertIn("math.clamp(math.min(1, sx, sy), Configs.cardModalMinScale, 1)", deck)

    def test_depth_and_cutscene_regressions_are_guarded(self) -> None:
        depth = (CLIENT / "DepthAtmosphere.luau").read_text(encoding="utf-8")
        self.assertIn("if zone ~= \"cinder\" then", depth)
        self.assertIn("restore()", depth)
        self.assertIn("ColorShift_Top", depth)
        self.assertIn("capture_surface()", depth)
        self.assertIn("ensure_atmosphere", depth)
        self.assertIn("No Lighting or Atmosphere is created or changed at module load", depth)
        cutscene = (CLIENT / "CutsceneController.luau").read_text(encoding="utf-8")
        configs = (SHARED / "Configs.luau").read_text(encoding="utf-8")
        self.assertIn("hide_guis", cutscene)
        self.assertIn("HiddenGemsCinematic", cutscene)
        self.assertIn("restore_guis", cutscene)
        self.assertIn("Enum.CameraType.Scriptable then Enum.CameraType.Custom", cutscene)
        self.assertIn("seenScenes", cutscene)
        self.assertIn("safe_position", cutscene)
        self.assertIn("Configs.cutsceneReturnSeconds, Enum.EasingStyle.Quad", cutscene)
        self.assertIn("cutsceneReturnSeconds = 0.6", configs)
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        self.assertIn('cutscene_for(player, state, "LegendaryFind", deposit.core.Position)', boot)

    def test_client_companions_are_wired(self) -> None:
        main = (CLIENT / "Main.client.luau").read_text(encoding="utf-8")
        for module in ("CardDeck", "CharacterIK", "CutsceneController", "DepthAtmosphere", "HitFeedback", "PartyTrail", "ToolAnimator", "ZoneSoundscape"):
            self.assertIn(f'require(script.Parent:WaitForChild("{module}"))', main)
            self.assertIn(f"{module}.start()", main)
        ik = (CLIENT / "CharacterIK.luau").read_text(encoding="utf-8")
        self.assertIn("Enum.IKControlType.Position", ik)
        self.assertIn("Enum.IKControlType.LookAt", ik)
        self.assertIn("math.min(0.98", ik)
        self.assertIn("25, dot, 75", ik)
        self.assertIn("HiddenGemsHandIK", ik)
        self.assertIn("VehicleSeat", ik)
        soundscape = (SHARED / "Deepworks.luau").read_text(encoding="utf-8")
        self.assertIn("Deepworks.soundscape", soundscape)
        beds = (CLIENT / "ZoneSoundscape.luau").read_text(encoding="utf-8")
        self.assertIn("Looped = true", beds)
        self.assertIn("HiddenGemsCinderBeds", beds)
        animator = (CLIENT / "ToolAnimator.luau").read_text(encoding="utf-8")
        self.assertIn("DrillRunning", animator)
        self.assertIn("scanner = CFrame.Angles", animator)

    def test_authored_specs_have_three_views_and_seven_points(self) -> None:
        expected = {
            "pickaxe.md",
            "utility-tools.md",
            "vehicles.md",
            "warden.md",
            "cards.md",
            "cinder-descent.md",
            "tideferry.md",
        }
        for name in expected:
            text = (SPECS / name).read_text(encoding="utf-8")
            self.assertIn("Hero view", text, name)
            self.assertIn("Turnaround view", text, name)
            self.assertIn("Exploded structural view", text, name)
            self.assertIn("Seven-point numerical build", text, name)
            self.assertIn("Conflict rule", text, name)
            self.assertIn("front", text.lower(), name)
            self.assertIn("side", text.lower(), name)
            self.assertIn("top", text.lower(), name)


if __name__ == "__main__":
    unittest.main()
