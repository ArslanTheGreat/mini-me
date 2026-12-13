"""Pass 160 gates: the pickaxe's look and its hit juice.

The profile table, the strike window and the hit-point rule are read from `Shared/PickaxeJuice.luau`, and the
effects are read from `Client/PickaxeJuiceClient.luau`. The swing itself is not this pass's file, so the test
also pins that the juice is wired by a wrapper and that no gameplay value is written from the client.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SHARED = BETA / "src" / "shared"
CLIENT = BETA / "src" / "client"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class ProfileTableTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.juice = text(SHARED / "PickaxeJuice.luau")
        cls.tiers = text(SHARED / "PickaxeTiers.luau")
        cls.client = text(CLIENT / "PickaxeJuiceClient.luau")

    def test_one_row_per_tier_we_have(self) -> None:
        keys = re.findall(r"^\t(\w+) = \{ key = \"(\w+)\"", self.juice, re.M)
        self.assertEqual([row[1] for row in keys], ["starter", "steel", "titanium", "obsidian", "void"])
        for key in ("starter", "steel", "titanium", "obsidian", "void"):
            self.assertIn(f'key = "{key}"', self.tiers, key)

    def test_every_row_carries_glow_width_and_life(self) -> None:
        rows = re.findall(r"^\t\w+ = \{ key = \"\w+\".*\},?$", self.juice, re.M)
        self.assertEqual(len(rows), 5)
        for row in rows:
            self.assertRegex(row, r"glow = Color3\.fromRGB\(\d+, \d+, \d+\)")
            self.assertRegex(row, r"trailWidth = \d\.\d+")
            self.assertRegex(row, r"trailLife = 0\.\d+")
            self.assertRegex(row, r"aura = 0\.\d+")

    def test_the_glow_matches_the_trail_colour_already_in_play(self) -> None:
        mine = text(CLIENT / "MineLifeClient.luau")
        for rgb in re.findall(r"glow = Color3\.fromRGB\((\d+, \d+, \d+)\)", self.juice):
            self.assertIn(f"Color3.fromRGB({rgb})", mine, rgb)

    def test_the_whole_pass_has_one_switch(self) -> None:
        self.assertIn("enabled = true", self.juice)
        for flag in ("trail", "aura", "flash", "chips", "sound", "shake", "numbers", "banner"):
            self.assertIn(f"\t{flag} = true", self.juice, flag)
            self.assertIn(f'Juice.on("{flag}")', self.client, flag)
        self.assertIn("if not CONFIG.enabled then", self.client)


class StrikeWindowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.juice = text(SHARED / "PickaxeJuice.luau")
        cls.clip = text(SHARED / "PickaxeClip.luau")
        cls.client = text(CLIENT / "PickaxeJuiceClient.luau")

    def test_the_window_is_frames_zero_to_twelve_of_twenty(self) -> None:
        self.assertIn("trailFromFrame = 0", self.juice)
        self.assertIn("trailToFrame = 12", self.juice)
        self.assertIn("PickaxeClip.LENGTH_FRAMES = 20", self.clip)
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", self.clip)
        self.assertIn("PickaxeJuice.CONFIG.trailFromFrame / fps", self.juice)
        self.assertIn("PickaxeJuice.CONFIG.trailToFrame / fps", self.juice)

    def test_the_trail_is_off_until_a_swing_opens_it(self) -> None:
        self.assertIn("trail.Enabled = false", self.client)
        self.assertIn("trail.Enabled = true", self.client)
        # the window closes on its own timer, so a swing that is cut short cannot leave it on
        self.assertIn("toSeconds + trail.Lifetime", self.client)

    def test_the_swing_is_wrapped_not_edited(self) -> None:
        swing = text(SHARED / "PickaxeSwing.luau")
        self.assertNotIn("Juice", swing)
        self.assertIn("local play = PickaxeSwing.play", self.client)
        self.assertIn("PickaxeSwing.play = function(character, kind, onImpact)", self.client)
        self.assertIn("local length = play(character, kind, onImpact)", self.client)


class HitFeedbackTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.juice = text(SHARED / "PickaxeJuice.luau")
        cls.client = text(CLIENT / "PickaxeJuiceClient.luau")
        cls.mining = text(BETA / "src" / "server" / "PhysicalMining.luau")

    def test_the_hit_event_is_the_one_the_server_already_sends(self) -> None:
        self.assertIn('fx:FireClient(player, face, tier, tool.trail, false)', self.mining)
        self.assertIn('fx:FireClient(player, face, tier, tool.trail, true)', self.mining)
        self.assertIn('remotes:WaitForChild("Impact", 20)', self.client)
        self.assertIn("impact.OnClientEvent:Connect(onImpact)", self.client)

    def test_the_sound_is_the_repo_id_and_only_its_pitch_varies(self) -> None:
        self.assertIn('soundId = "rbxassetid://6895079853"', self.juice)
        self.assertIn("6895079853", self.mining)
        self.assertIn("sound.PlaybackSpeed = Juice.pitch()", self.client)
        self.assertIn("math.random() * (c.soundPitchHigh - c.soundPitchLow)", self.juice)

    def test_the_heavy_slam_shakes_more_than_the_light_sweep(self) -> None:
        light = re.search(r"shakeLight = \{ amplitude = ([\d.]+), seconds = ([\d.]+) \}", self.juice)
        heavy = re.search(r"shakeHeavy = \{ amplitude = ([\d.]+), seconds = ([\d.]+) \}", self.juice)
        self.assertIsNotNone(light)
        self.assertIsNotNone(heavy)
        self.assertGreater(float(heavy.group(1)), float(light.group(1)))
        self.assertGreater(float(heavy.group(2)), float(light.group(2)))
        self.assertIn("shake(breaking == true)", self.client)

    def test_the_number_is_the_server_hit_rule_not_a_roll(self) -> None:
        self.assertIn("function PickaxeJuice.hitPoints(pick, hits)", self.juice)
        self.assertIn("if p >= 2 and h > 0 and h % 3 == 0 then", self.juice)
        self.assertIn('seam:GetAttribute("MineStr")', self.client)
        self.assertIn("Juice.hitPoints(player:GetAttribute(\"BETA_Pick\"), hits)", self.client)
        # the only random in the client is the pitch and the chip spread, never a number or a grade
        self.assertNotIn("math.random", self.client.split("local function onCorePop")[1].split("local function onImpact")[0])

    def test_the_banner_reads_the_drop_event(self) -> None:
        self.assertIn('remotes:WaitForChild("CorePop", 20)', self.client)
        self.assertIn("pop.OnClientEvent:Connect(onCorePop)", self.client)
        self.assertIn('core:GetAttribute("Grade")', self.client)
        self.assertIn("Juice.isRare(grade)", self.client)
        self.assertIn("rareGrade = 4", self.juice)
        # the core the event made is the only source: no makeCore, no roll, no second event
        self.assertNotIn("makeCore", self.client)
        self.assertNotIn("FireServer", self.client)


class ClientOnlyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.client = text(CLIENT / "PickaxeJuiceClient.luau")

    def test_the_client_writes_no_gameplay_value(self) -> None:
        # a read of the seam's own hit count is fine; a write of any gameplay value is not
        for forbidden in ("FireServer", "SetAttribute", "addDust", "MiningService", "Spent\", true"):
            self.assertNotIn(forbidden, self.client, forbidden)
        self.assertIn('seam:GetAttribute("MineStr")', self.client)

    def test_nothing_is_made_per_frame(self) -> None:
        loop = self.client[self.client.index("local function shake"):self.client.index("local function flash")]
        self.assertNotIn("Instance.new", loop)
        self.assertIn("RunService.RenderStepped:Wait()", loop)

    def test_every_connection_closes_on_unequip_and_on_death(self) -> None:
        self.assertIn("local function disconnectAll()", self.client)
        self.assertIn("humanoid.Died:Connect", self.client)
        self.assertIn("disconnectAll()", self.client.split("humanoid.Died:Connect")[1].split("end))")[0])
        self.assertIn("child == state.tool", self.client)
        self.assertIn("releaseTool()", self.client)
        self.assertIn("state.trail:Destroy()", self.client)
        self.assertIn("state.aura:Destroy()", self.client)

    def test_the_trail_and_aura_are_parts_of_the_handle_not_new_meshes(self) -> None:
        self.assertIn('Instance.new("Trail")', self.client)
        self.assertIn('Instance.new("PointLight")', self.client)
        self.assertNotIn("MeshId", self.client)
        self.assertNotIn("MeshPart", self.client)


if __name__ == "__main__":
    unittest.main()
