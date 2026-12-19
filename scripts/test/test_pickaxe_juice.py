"""Pass 160 gates: the pickaxe's look and its hit juice.

The profile table and the hit-point rule are read from `Shared/PickaxeJuice.luau`, and the effects are read
from `Client/PickaxeJuiceClient.luau`. The swing trail and aura are gone, the swing is not wrapped here, and no
gameplay value is written from the client.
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

    def test_one_row_per_rung_of_the_ladder(self) -> None:
        # pass 165: the ladder runs wood to uranium, and the profile table is built from it, not written twice
        ladder = text(SHARED / "PickaxeLadder.luau")
        keys = re.findall(r'\{ key = "(\w+)", name =', ladder)
        self.assertEqual(keys[0], "wood", "the first rung is wood")
        self.assertEqual(keys[-1], "uranium", "the last rung is uranium")
        self.assertGreaterEqual(len(keys), 8)
        self.assertIn("for i, row in ipairs(PickaxeLadder.rows) do", self.juice)
        self.assertIn("PickaxeJuice.PROFILES[row.key] = {", self.juice)
        self.assertIn("PickaxeJuice.ORDER = PickaxeLadder.order()", self.juice)

    def test_every_row_carries_glow_width_and_life(self) -> None:
        block = self.juice[self.juice.index("PickaxeJuice.PROFILES[row.key]"):]
        block = block[: block.index("PickaxeJuice.ORDER")]
        self.assertIn("glow = Color3.fromRGB(row.glow[1], row.glow[2], row.glow[3])", block)
        self.assertIn("trailWidth = 1.00 + 0.50 * k", block)
        self.assertIn("trailLife = 0.18 + 0.12 * k", block)
        self.assertIn("aura = 0.25 + 0.35 * k", block)

    def test_the_glow_comes_from_the_ladder_not_a_second_table(self) -> None:
        block = self.juice[self.juice.index("PickaxeJuice.PROFILES = {}"):]
        block = block[: block.index("PickaxeJuice.ORDER")]
        self.assertNotIn("Color3.fromRGB(228", block, "a colour written here would drift from the ladder")
        self.assertIn("row.glow", block)

    def test_the_whole_pass_has_one_switch(self) -> None:
        self.assertIn("enabled = true", self.juice)
        # Pass 337: the white Neon hit flash is off (play still bloomed over pick head, torso and seam).
        self.assertIn("\tflash = false", self.juice, "flash")
        self.assertIn('Juice.on("flash")', self.client, "flash")
        for flag in ("chips", "sound", "shake", "numbers", "banner"):
            self.assertIn(f"\t{flag} = true", self.juice, flag)
            self.assertIn(f'Juice.on("{flag}")', self.client, flag)
        for gone in ("trail", "aura"):
            self.assertNotIn(f'Juice.on("{gone}")', self.client, gone)
        self.assertIn("if not CONFIG.enabled then", self.client)


class StrikeWindowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.juice = text(SHARED / "PickaxeJuice.luau")
        cls.clip = text(SHARED / "PickaxeClip.luau")
        cls.client = text(CLIENT / "PickaxeJuiceClient.luau")

    def test_the_window_is_read_from_the_clip_not_from_a_second(self) -> None:
        # pass 167: 20 frames at 30 fps, contact on frame 7 at 0.2333 s, follow on frame 12 at 0.4000 s
        self.assertIn("PickaxeClip.LENGTH_FRAMES = 20", self.clip)
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", self.clip)
        self.assertIn("PickaxeClip.FOLLOW_FRAME = 12", self.clip)
        self.assertIn("local endFrame = tonumber(PickaxeClip.FOLLOW_FRAME)", self.juice)
        self.assertIn("local fps = tonumber(PickaxeClip.FPS) or 30", self.juice)
        # no hard-coded frame window and no hard-coded second in the window
        self.assertNotIn("trailToFrame", self.juice)
        self.assertNotIn("0.4000", self.juice.split("CONFIG")[-1])

    def test_no_trail_or_aura_parts_or_attachments_remain(self) -> None:
        for gone in ("HG_TrailA", "HG_TrailB", "HG_Slash", "HG_Aura",
                     'Instance.new("Trail")', 'Instance.new("Attachment")', 'Instance.new("PointLight")',
                     "buildTrail", "buildAura", "openTrailWindow", "state.trail", "state.aura"):
            self.assertNotIn(gone, self.client, "pickaxe trail/aura is still in PickaxeJuiceClient: " + gone)
        mine = text(CLIENT / "MineLifeClient.luau")
        for gone in ("SwingTrail", "HG_TrailPool", "TOOL_TRAIL", "ensureTrailPool", "trailSlots"):
            self.assertNotIn(gone, mine, "yellow swing trail is still in MineLifeClient: " + gone)
        self.assertIn("PickaxeSwing.play(ch, \"swing\", onImpact)", mine)

    def test_the_swing_is_not_wrapped_or_edited(self) -> None:
        swing = text(SHARED / "PickaxeSwing.luau")
        self.assertNotIn("Juice", swing)
        self.assertNotIn("PickaxeSwing", self.client)
        self.assertNotIn("HG_JuiceWrapped", self.client)
        self.assertNotIn("PickaxeSwing.play", self.client)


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
        self.assertIn("sound.PlaybackSpeed = soundPitch(Juice.pitch()", self.client)
        self.assertIn("math.random() * (high - low)", self.juice)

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
        self.assertIn("Juice.hitPoints(pickNow(), hits)", self.client)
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
        self.assertNotIn("state.trail", self.client)
        self.assertNotIn("state.aura", self.client)

    def test_pickaxe_has_no_trail_aura_or_new_mesh(self) -> None:
        code = "\n".join(line.split("--", 1)[0] for line in self.client.splitlines())
        for gone in ('Instance.new("Trail")', 'Instance.new("PointLight")', 'Instance.new("Attachment")'):
            self.assertNotIn(gone, code)
        self.assertNotIn("MeshId", self.client)
        self.assertNotIn("MeshPart", self.client)
        self.assertIn('Instance.new("Part")', self.client)  # only the pooled hit flash/chips/numbers

    def test_respawn_and_tool_rebind_cannot_rebuild_trail_or_aura(self) -> None:
        client = self.client
        mine = text(CLIENT / "MineLifeClient.luau")

        def block(source: str, start: str, end: str) -> str:
            at = source.index(start)
            return source[at:source.index(end, at)]

        def clean(body: str) -> str:
            return "\n".join(line.split("--", 1)[0] for line in body.splitlines()).lower()

        def trail_faults(label: str, body: str) -> list[str]:
            found = []
            code = clean(body)
            for gone in ("instance.new", "trail", "aura", "hg_slash", "pointlight", "attachment", "beam"):
                if gone in code:
                    found.append(f"{label}: {gone}")
            return found

        blocks = {
            "juice bindTool": block(client, "local function bindTool(tool)", "local function releaseTool()"),
            "juice releaseTool": block(client, "local function releaseTool()", "local function watchCharacter(character)"),
            "juice watchCharacter": block(client, "local function watchCharacter(character)", "local remotes = ReplicatedStorage:WaitForChild("),
            "juice CharacterAdded": block(client, "player.CharacterAdded:Connect(function(character)", "Players.PlayerRemoving:Connect"),
            "mine swingArm": block(mine, "local function swingArm(onImpact)", "local function toolOnCharacter()"),
            "mine CharacterAdded": block(mine, "player.CharacterAdded:Connect(function(char)", "return \"MineLifeClient ready\""),
        }
        for label, body in blocks.items():
            self.assertEqual([], trail_faults(label, body),
                             "respawn or tool rebind can bring the trail/aura back: " + label)
        # The guard catches the old respawn/rebind pattern: creating a trail or aura in a rebind path.
        bad = 'local function watchCharacter(character)\n\tlocal trail = Instance.new("Trail")\nend\n'
        self.assertTrue(trail_faults("regressed respawn", bad),
                        "the respawn trail guard must fail when a rebind builds a trail or aura")


if __name__ == "__main__":
    unittest.main()
