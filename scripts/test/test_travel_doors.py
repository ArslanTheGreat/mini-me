"""Pass 119: the two travel doors by the quest board.

Source-level checks only: the place ids, the retry cap, the order (save, then teleport), the prompt that works
without a keyboard, and the honest wording. No game and no network.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
DOORS = BETA / "src" / "server" / "TravelDoors.luau"
CLIENT = BETA / "src" / "client" / "TravelDoorsClient.luau"
CAVERN = BETA / "src" / "server" / "VillageCavern.luau"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TravelDoorsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(DOORS)
        self.client = text(CLIENT)

    def test_the_two_place_ids_are_the_maps(self) -> None:
        self.assertIn("placeId = 88551879661322", self.src)
        self.assertIn("placeId = 91217345840369", self.src)
        self.assertIn('key = "HollowLanterns"', self.src)
        self.assertIn('key = "LostMeridian"', self.src)

    def test_every_value_lives_in_one_config_table(self) -> None:
        self.assertIn("local Config = {", self.src)
        for key in ("cooldown", "attempts", "retryDelay", "floodDelay", "settleDelay", "message", "folder"):
            self.assertIn(key + " =", self.src, key)
        # no bare numbers in the teleport call itself
        self.assertNotRegex(self.src, r"TeleportAsync\(\s*\d")

    def test_the_retry_cap_is_the_documented_five(self) -> None:
        self.assertIn("attempts = 5", self.src)
        self.assertIn("count > Config.attempts", self.src)

    def test_save_runs_before_the_teleport(self) -> None:
        # runtime order inside travel(): the save call, then the first attempt
        body = self.src[self.src.index("local function travel("):]
        body = body[: body.index("\nend")]
        self.assertIn("Save.save(player)", body)
        self.assertIn("attempt(player, door, 1, nil)", body)
        self.assertLess(body.index("Save.save(player)"), body.index("attempt(player, door, 1, nil)"),
                        "the profile must be written before the jump")

    def test_the_call_uses_teleport_options(self) -> None:
        self.assertIn('Instance.new("TeleportOptions")', self.src)
        self.assertIn("SetTeleportData", self.src)
        self.assertIn("TeleportService:TeleportAsync(door.placeId, { player }, opts)", self.src)

    def test_teleport_init_failed_is_handled_on_both_sides(self) -> None:
        self.assertIn("TeleportService.TeleportInitFailed:Connect", self.src)
        self.assertIn("TeleportService.TeleportInitFailed:Connect", self.client)
        self.assertIn("Enum.TeleportResult.Flooded", self.src)

    def test_the_player_is_told_the_truth(self) -> None:
        self.assertIn('message = "This route is not open yet."', self.src)
        self.assertIn("This route is not open yet.", self.client, "the client keeps a fallback copy")

    def test_the_prompt_works_without_a_keyboard(self) -> None:
        self.assertIn('Instance.new("ProximityPrompt")', self.src)
        self.assertIn("HoldDuration = Config.prompt.hold", self.src)
        self.assertIn("hold = 0", self.src)
        self.assertIn("RequiresLineOfSight = false", self.src)
        self.assertIn("MaxActivationDistance = Config.prompt.distance", self.src)

    def test_the_doors_stand_by_the_quest_board_and_face_the_plaza(self) -> None:
        self.assertIn("Vector3.new(4022, 0.6, 802)", self.src)
        self.assertIn("Vector3.new(4022, 0.6, 816)", self.src)
        self.assertIn("facing = Vector3.new(-1, 0, 0)", self.src)
        # 14 studs apart with an 8 stud frame leaves the 6 stud gap the brief asks for
        self.assertIn("width = 8", self.src)

    def test_the_frame_is_eight_wide_and_nine_tall_with_a_lit_gem(self) -> None:
        self.assertIn("height = 9", self.src)
        self.assertIn('gem.Material = Enum.Material.Neon', self.src)
        self.assertIn('Instance.new("PointLight")', self.src)
        self.assertIn("Anchored = true", self.src)

    def test_nothing_is_deleted(self) -> None:
        self.assertNotIn(":Destroy()", self.src, "the doors are reused, never destroyed")
        self.assertNotIn(":ClearAllChildren()", self.src)

    def test_it_is_started_from_the_village(self) -> None:
        self.assertIn('require(script.Parent:WaitForChild("TravelDoors"))', text(CAVERN))
        self.assertIn("TravelDoors.start()", text(CAVERN))

    def test_it_does_not_touch_the_mine_cards_girls_or_pickaxe(self) -> None:
        for word in ("MiningService", "GirlCards", "CardArt", "Pickaxe", "ToolOwn", "HudClient"):
            self.assertNotIn(word, self.src, word)


if __name__ == "__main__":
    unittest.main()
