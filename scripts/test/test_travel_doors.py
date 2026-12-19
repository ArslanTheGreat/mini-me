"""Pass 119 and 120: the travel doors in the village and in the two map places.

Source-level checks only: the place ids live in one shared Config, the retry cap, the order (save, then
teleport), the prompt that works without a keyboard, and the honest wording. No game and no network.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
DOORS = BETA / "src" / "server" / "TravelDoors.luau"
CLIENT = BETA / "src" / "client" / "TravelDoorsClient.luau"
CONFIG = BETA / "src" / "shared" / "Config.luau"
CAVERN = BETA / "src" / "server" / "VillageCavern.luau"

WELLMOUTH = "102583151469622"
HOLLOW = "107283362385679"
MERIDIAN = "86033568702773"
DEAD = ("88551879661322", "91217345840369")


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TravelDoorsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(DOORS)
        self.client = text(CLIENT)
        self.config = text(CONFIG)

    def test_the_three_live_places_are_in_one_shared_config(self) -> None:
        self.assertIn("Config.Warp = {", self.config)
        block = self.config[self.config.index("Config.Warp = {"):]
        block = block[: block.index("\n}")]
        self.assertIn(f"Wellmouth = {WELLMOUTH}", block)
        self.assertIn(f"HollowLanterns = {HOLLOW}", block)
        self.assertIn(f"LostMeridian = {MERIDIAN}", block)
        self.assertIn("CooldownSeconds = 8", block)

    def test_the_dead_ids_are_gone_from_the_source(self) -> None:
        for path in (DOORS, CONFIG, CLIENT):
            src = text(path)
            for dead in DEAD:
                self.assertNotIn(dead, src, f"{dead} still in {path.name}")

    def test_the_doors_read_the_shared_config(self) -> None:
        self.assertIn('require(Shared:WaitForChild("Config"))', self.src)
        self.assertIn("local Places = Warp.Places", self.src)
        self.assertIn("cooldown = cooldownSeconds(Warp.CooldownSeconds)", self.src)
        self.assertIn("TeleportAsync(Places[door.key]", self.src)

    def test_every_place_has_its_own_pair(self) -> None:
        for place in (WELLMOUTH, HOLLOW, MERIDIAN):
            self.assertIn(f"[Places.", self.src)
        self.assertIn("[Places.Wellmouth] = {", self.src)
        self.assertIn("[Places.HollowLanterns] = {", self.src)
        self.assertIn("[Places.LostMeridian] = {", self.src)
        # BETA keeps the pair by the quest board
        self.assertIn("Vector3.new(4022, 0.6, 802)", self.src)
        self.assertIn("Vector3.new(4022, 0.6, 816)", self.src)
        # each map puts the pair either side of the path to its return gate
        self.assertIn("Vector3.new(-7, 1.9, 4)", self.src)
        self.assertIn("Vector3.new(7, 1.1, 4)", self.src)

    def test_the_retry_cap_is_the_documented_five(self) -> None:
        self.assertIn("attempts = 5", self.src)
        self.assertIn("count > Cfg.attempts", self.src)

    def test_save_runs_before_the_teleport(self) -> None:
        body = self.src[self.src.index("local function travel("):]
        body = body[: body.index("\nend")]
        self.assertIn("Save.save(player)", body)
        self.assertIn("attempt(player, door, 1, nil)", body)
        self.assertLess(body.index("Save.save(player)"), body.index("attempt(player, door, 1, nil)"),
                        "the profile must be written before the jump")

    def test_the_call_uses_teleport_options(self) -> None:
        self.assertIn('Instance.new("TeleportOptions")', self.src)
        self.assertIn("SetTeleportData", self.src)

    def test_teleport_init_failed_is_handled_on_both_sides(self) -> None:
        self.assertIn("TeleportService.TeleportInitFailed:Connect", self.src)
        self.assertIn("TeleportService.TeleportInitFailed:Connect", self.client)
        self.assertIn("Enum.TeleportResult.Flooded", self.src)

    def test_the_player_is_told_the_truth(self) -> None:
        self.assertIn('message = "This route is not open yet."', self.src)
        self.assertIn("This route is not open yet.", self.client, "the client keeps a fallback copy")

    def test_the_prompt_works_without_a_keyboard(self) -> None:
        self.assertIn('Instance.new("ProximityPrompt")', self.src)
        self.assertIn("HoldDuration = Cfg.prompt.hold", self.src)
        self.assertIn("hold = 0", self.src)
        self.assertIn("RequiresLineOfSight = false", self.src)
        self.assertIn("MaxActivationDistance = Cfg.prompt.distance", self.src)
        self.assertIn("prompt.Parent = rift", self.src, "the prompt hangs on the rift, not inside the stone")

    def test_the_frame_is_eight_wide_and_nine_tall_with_a_lit_gem(self) -> None:
        self.assertIn("width = 8", self.src)
        self.assertIn("height = 9", self.src)
        self.assertIn('piece(model, "Gem", Vector3.new(Cfg.gemSize, Cfg.gemSize, Cfg.gemSize)', self.src)
        # Pass 141: the gem takes the door's own rift colour, so gold is only on an arch that leads to
        # Wellmouth. The assertion still holds that the gem is a lit neon part in the door's colour.
        self.assertIn("at(0, h + Cfg.gemSize / 2, 0), colour, Enum.Material.Neon)", self.src)
        self.assertIn('Instance.new("PointLight")', self.src)
        self.assertIn("Anchored = true", self.src)
        self.assertIn("groundAt(", self.src, "the frame is put on the ground, never in the air")

    def test_nothing_is_deleted(self) -> None:
        self.assertNotIn(":Destroy()", self.src, "the doors are reused, never destroyed")
        self.assertNotIn(":ClearAllChildren()", self.src)

    def test_it_starts_in_beta_and_in_a_map(self) -> None:
        self.assertIn('require(script.Parent:WaitForChild("TravelDoors"))', text(CAVERN))
        self.assertIn("TravelDoors.start()", text(CAVERN))
        self.assertIn('if script:IsA("Script") then', self.src, "a map place starts it itself")

    def test_it_does_not_touch_the_mine_cards_girls_or_pickaxe(self) -> None:
        for word in ("MiningService", "GirlCards", "CardArt", "Pickaxe", "ToolOwn", "HudClient"):
            self.assertNotIn(word, self.src, word)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PortalRiftTest(unittest.TestCase):
    """Pass 134: the doorway is a portal. One rig, one colour per place, one step of brightness."""

    def setUp(self) -> None:
        self.src = text(DOORS)

    def test_the_rift_is_the_size_of_the_opening(self) -> None:
        self.assertIn("local openingW = w - post * 2", self.src)
        self.assertIn("local openingH = h - Cfg.lintel - 0.4", self.src)
        self.assertIn('piece(model, "Rift", Vector3.new(openingW, openingH, 1.2)', self.src)
        self.assertIn("rift.Shape = Enum.PartType.Ball", self.src)
        self.assertIn("rift.CanCollide = false", self.src, "the clear height must stay clear")

    def test_one_colour_per_place(self) -> None:
        self.assertIn("colour = Color3.fromRGB(255, 196, 96)", self.src, "gold for Wellmouth")
        self.assertIn("colour = Color3.fromRGB(64, 214, 176)", self.src, "green-teal for Hollow Lanterns")
        self.assertIn("colour = Color3.fromRGB(126, 112, 255)", self.src, "blue-violet for Lost Meridian")

    def test_the_brightness_is_one_step_at_twelve_studs(self) -> None:
        self.assertIn("nearStuds = 12", self.src)
        self.assertIn("rimFar = 0.6", self.src)
        self.assertIn("rimNear = 1.5", self.src)
        self.assertIn("floorFar = 0.4", self.src)
        self.assertIn("floorNear = 1.2", self.src)
        self.assertIn("r.rimLight.Brightness = if near then Cfg.portal.rimNear else Cfg.portal.rimFar", self.src)

    def test_the_surface_turns_with_two_blades_and_no_swirl(self) -> None:
        # Pass 145: three cross-pieces read as a swirl on screen, so the surface turns with two
        # blades 180 degrees apart and the old bands are set aside hidden. The half turn is 36
        # degrees in 2.01 s in Play, which is this rate.
        self.assertIn("turnDeg = 18", self.src)
        self.assertIn("blades = 2", self.src)
        self.assertIn("r.turn:PivotTo(r.centre * CFrame.Angles(0, 0, r.angle))", self.src)
        self.assertNotIn("r.swirl:PivotTo(", self.src, "pass 145 removed the swirl pivot")
        self.assertNotIn("bands = 3", self.src)
        self.assertNotIn('"Band" .. i', self.src, "no spiral cross-pieces")
        self.assertIn('turn.Name = "RiftTurn"', self.src)
        self.assertIn("RiftSwirl_legacy", self.src, "the old bands are set aside, not left on screen")

    def test_one_loop_and_nothing_made_while_it_runs(self) -> None:
        self.assertEqual(self.src.count("RunService.Heartbeat:Connect"), 1)
        self.assertIn('workspace:GetAttribute("HG_PortalLoop")', self.src)
        loop = self.src[self.src.index("local function startPortalLoop"):]
        loop = loop[: loop.index("\nend\n")]
        self.assertNotIn("Instance.new", loop, "no instance may be made in the loop")

    def test_the_doorway_is_set_aside_not_deleted(self) -> None:
        self.assertIn('for _, name in ipairs({ "Panel", "BraceLeft", "BraceRight", "Brace", "Handle" })', self.src)
        self.assertIn('old.Name = name .. "_legacy"', self.src)
        self.assertNotIn(":Destroy()", self.src)

    def test_the_hum_is_a_fixed_slot(self) -> None:
        self.assertIn('hum.Name = "Hum"', self.src)
        self.assertIn("hum.Looped = true", self.src)
        self.assertIn("hum.RollOffMinDistance = 40", self.src)
        self.assertIn("r.hum.Volume = Cfg.portal.humFar", self.src)


if __name__ == "__main__":
    unittest.main()
