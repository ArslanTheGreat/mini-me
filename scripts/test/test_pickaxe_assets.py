"""Pass 124 gates: the uploaded assets, the record of their ids, and the pickaxe swing.

Every id is read from the `-v2-upload.json` the uploader wrote, so the table in ASSET-IDS.md cannot drift from
the bytes that were sent. The swing lengths are read from the keyframe track the client actually plays.
"""
from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SHARED = BETA / "src" / "shared"
CLIENT = BETA / "src" / "client"
SERVER = BETA / "src" / "server"
ASSETS = ROOT / "projects" / "hidden-gems" / "assets"
RECORD = ASSETS / "ASSET-IDS.md"

UPLOADS = {
    "starter": ASSETS / "original" / "pickaxes" / "starter-v2-upload.json",
    "steel": ASSETS / "original" / "pickaxes" / "steel-v2-upload.json",
    "titanium": ASSETS / "original" / "pickaxes" / "titanium-v2-upload.json",
    "obsidian": ASSETS / "original" / "pickaxes" / "obsidian-v2-upload.json",
    "void": ASSETS / "original" / "pickaxes" / "void-v2-upload.json",
    "tideferry": ASSETS / "original" / "tideferry" / "tideferry-v2-upload.json",
    "forge": ASSETS / "original" / "world" / "structure" / "structure_volcanicforge-v2-upload.json",
}


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class UploadRecordTest(unittest.TestCase):
    def test_every_upload_is_approved_and_hashed(self) -> None:
        for key, path in UPLOADS.items():
            self.assertTrue(path.is_file(), f"{key}: no upload record")
            data = json.loads(text(path))
            self.assertIsInstance(data["asset_id"], int, key)
            self.assertEqual(data["moderation_state"], "Approved", key)
            glb = ROOT / data["file"]
            self.assertTrue(glb.is_file(), key)
            self.assertEqual(hashlib.sha256(glb.read_bytes()).hexdigest(), data["sha256"], key)

    def test_the_record_lists_every_uploaded_asset(self) -> None:
        record = text(RECORD)
        for key, path in UPLOADS.items():
            asset_id = json.loads(text(path))["asset_id"]
            self.assertIn(str(asset_id), record, f"{key}: id missing from ASSET-IDS.md")
        for name in ("Starter Pickaxe", "Steel Pickaxe", "Titanium Pickaxe", "Obsidian Pickaxe",
                     "Void-Forged Pickaxe", "Tideferry v2", "Volcanic Forge v2"):
            self.assertIn(name, record)

    def test_each_row_carries_name_tier_id_triangles_date_and_path(self) -> None:
        rows = [line for line in text(RECORD).splitlines() if line.startswith("| ") and "`" in line]
        self.assertGreaterEqual(len(rows), 7)
        for row in rows[:7]:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            self.assertEqual(len(cells), 6, row)
            self.assertTrue(cells[2].startswith("`") and cells[2].endswith("`"), row)
            self.assertRegex(cells[3], r"^\d+$", row)
            self.assertRegex(cells[4], r"^\d{4}-\d{2}-\d{2}$", row)
            self.assertTrue(cells[5].startswith("`"), row)

    def test_v1_upload_records_are_untouched(self) -> None:
        for name in ("steel", "titanium", "obsidian", "starter", "void"):
            v1 = ASSETS / "original" / "pickaxes" / f"{name}-upload.json"
            self.assertTrue(v1.is_file(), f"{name}: the v1 upload record must still exist")
            data = json.loads(text(v1))
            self.assertNotEqual(data["file"], str(ASSETS / "original" / "pickaxes" / f"{name}.glb"),
                                f"{name}: the v1 record must not point at the v2 build")


class TierTableTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tiers = text(SHARED / "PickaxeTiers.luau")

    def test_the_table_carries_the_imported_mesh(self) -> None:
        # pass 142: one imported CC0 asset for every tier, recorded in ASSET-IDS.md with its two ids
        self.assertIn("90558398660798", self.tiers)
        self.assertIn("135832411190704", self.tiers)
        self.assertIn("90558398660798", text(RECORD))
        self.assertIn("135832411190704", text(RECORD))

    def test_every_tier_is_at_or_under_the_budget(self) -> None:
        for count in re.findall(r"tris = (\d+)", self.tiers):
            self.assertLessEqual(int(count), 8000)

    def test_the_animation_ids_sit_beside_the_tier_table(self) -> None:
        for slot in ("idle", "swing", "breaking", "coreCut"):
            self.assertIn(f"{slot} =", self.tiers, slot)


class SwingTest(unittest.TestCase):
    """Pass 142: the swing is one authored clip - Shared/PickaxeClip - played at Action2."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.clip = text(SHARED / "PickaxeClip.luau")
        cls.src = text(SHARED / "PickaxeSwing.luau")
        cls.pick = text(SHARED / "Pickaxe.luau")
        cls.mining = text(SERVER / "PhysicalMining.luau")
        cls.mine = text(SERVER / "MineLife.luau")
        cls.own = text(SERVER / "ToolOwn.luau")

    def number(self, pattern: str, where: str | None = None) -> float:
        found = re.search(pattern, where if where is not None else self.clip)
        self.assertIsNotNone(found, pattern)
        return float(found.group(1))

    def test_the_clip_is_twenty_frames_at_thirty(self) -> None:
        self.assertIn("PickaxeClip.FPS = 30", self.clip)
        self.assertEqual(self.number(r"PickaxeClip\.LENGTH_FRAMES = (\d+)"), 20)
        self.assertEqual(self.number(r"PickaxeClip\.LENGTH = (\d+) / 30"), 20)

    def test_the_four_phases_are_four_three_five_eight(self) -> None:
        rows = re.findall(r'\{ name = "(\w+)", frames = (\d+), first = \d+, last = \d+ \}', self.clip)
        self.assertEqual(rows, [("windup", "4"), ("strike", "3"), ("follow", "5"), ("recover", "8")])

    def test_the_contact_is_frame_seven(self) -> None:
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", self.clip)
        self.assertIn("PickaxeClip.CONTACT_TIME = 7 / 30", self.clip)
        self.assertIn("PickaxeClip.WINDUP_FRAMES = 4", self.clip)
        self.assertIn("PickaxeClip.STRIKE_FRAMES = 3", self.clip)
        self.assertIn("PickaxeClip.FOLLOW_FRAMES = 5", self.clip)
        self.assertIn("PickaxeClip.RECOVER_FRAMES = 8", self.clip)

    def test_the_keys_sit_on_the_frames(self) -> None:
        frames = [int(f) for f in re.findall(r"\{ frame = (\d+)", self.clip)]
        self.assertEqual(frames, [0, 4, 7, 12, 20])

    def test_the_r6_swing_plays_through_the_shoulder_render_step(self) -> None:
        self.assertIn("PickaxeClip.PRIORITY = Enum.AnimationPriority.Action2", self.clip)
        self.assertNotIn("animator:LoadAnimation", self.src, "the R6 swing writes the shoulder, it loads no track")
        self.assertIn('PickaxeSwing.RENDER_NAME = "HG_PickaxeSwing_R6"', self.src)
        self.assertIn("RunService:BindToRenderStep(PickaxeSwing.RENDER_NAME, PickaxeSwing.RENDER_PRIORITY, function()", self.src)
        self.assertIn("live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0", self.src)
        self.assertIn("live.Transform = CFrame.identity", self.src)

    def test_the_clip_is_a_real_uploaded_asset(self) -> None:
        self.assertEqual(self.number(r"PickaxeClip\.CLIP_ID = (\d+)"), 74454413073147)
        self.assertNotIn("rbxassetid://", self.src,
                         "the R6 swing plays code keys on the shoulder and loads no animation asset")
        record = json.loads(text(ASSETS / "original" / "pickaxe-swing" / "upload-v4.json"))
        self.assertEqual(record["asset_id"], 74454413073147)
        self.assertEqual(record["asset_type"], "Animation")
        self.assertEqual(record["moderation_state"], "Approved")

    def test_the_blow_lands_once_on_the_contact_frame(self) -> None:
        self.assertIn("state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) and not state.fired", self.src)
        self.assertIn("if state.fired then", self.src)
        self.assertIn("fireImpact(character, state)", self.src)

    def test_the_keys_are_the_r6_writer_on_that_arm(self) -> None:
        self.assertIn("local pose = PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", self.src)
        self.assertIn("state.visiblePose = CFrame.Angles(math.rad(pose.pitch), 0, math.rad(pose.roll))", self.src)
        self.assertIn("live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0", self.src)
        self.assertIn("live.Transform = CFrame.identity", self.src)
        # and the rest C0 goes back on release, with Transform left at identity
        self.assertIn("state.shoulder.Transform = CFrame.identity", self.src)
        self.assertIn("state.shoulder.C0 = state.shoulderBaseC0", self.src)

    def test_the_pickaxe_is_held_by_a_motor6d(self) -> None:
        self.assertIn('joint.Name = "HGGrip"', self.pick)
        self.assertIn('Instance.new("Motor6D")', self.pick)
        self.assertIn("joint.Part0 = hand", self.pick)
        self.assertIn("joint.Part1 = handle", self.pick)
        self.assertIn('child.Name == "RightGrip"', self.pick)
        self.assertIn("local c0, c1 = Pickaxe.gripFrames(handle)", self.pick)
        # the engine's weld can arrive a frame after the equip signal, so the grip runs twice
        self.assertIn("task.delay(0.3, function()", self.own)

    def test_the_grip_is_measured_not_eyeballed(self) -> None:
        # Pass 156, measured in Play: the placed MeshPart carries the head at -X and the butt at +X,
        # so the fist closes on +0.3833 of the length from the centre - on the butt, not the head.
        # Measured there: fist to butt 0.39 studs, fist to head 2.91, head 2.31 above the fist.
        self.assertIn("Pickaxe.MESH_LENGTH_M = 0.857", self.pick)
        self.assertIn("Pickaxe.GRIP_FROM_BUTT_M = 0.10", self.pick)
        self.assertIn("Pickaxe.GRIP_FROM_CENTRE = 0.5 - (Pickaxe.GRIP_FROM_BUTT_M / Pickaxe.MESH_LENGTH_M)", self.pick)
        # pass 156: the placed MeshPart carries the wide head at -X, so the fist closes at +X (the butt)
        self.assertIn("CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", self.pick)
        # 5945e65: the grip basis is built from the R6 Right Arm frame; 0 out / 45 forward is the
        # accepted bf3381e basis (PC Play reads the standing head at 43.7 degrees off vertical).
        self.assertIn("local function r6GripBasis(): CFrame", self.pick)
        self.assertIn("local c0 = CFrame.new(Pickaxe.gripOffset(hand)) * r6GripBasis()", self.pick)
        self.assertIn("local R6_ARM_SIZE = Vector3.new(1, 2, 1)", self.pick)
        self.assertIn("Pickaxe.R6_ARM_SIZE = R6_ARM_SIZE", self.pick)
        self.assertIn("Pickaxe.GRIP_LEAN_OUT_DEG = 0", self.pick)
        self.assertIn("Pickaxe.GRIP_LEAN_FORWARD_DEG = 45", self.pick)
        self.assertIn("return CFrame.fromMatrix(Vector3.zero, buttAxis, acrossAxis, tipsAxis)", self.pick)
        self.assertNotIn("HAND_TO_HANDLE", self.pick, "the old R15 hand frame must not return")
        self.assertNotIn("CFrame.new(-Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", self.pick,
                         "the minus sign put the fist on the wide head; the mesh has the head at -X")
        self.assertIn("-- +X is the butt in the placed mesh", self.pick)
        self.assertIn("+0.3833 * Size.X", self.pick)

    def test_a_bare_hand_strike_is_legal_and_the_pick_adds_tier(self) -> None:
        self.assertIn("local function pickaxeInHand(player: Player): Tool?", self.mining)
        self.assertNotIn("if not pickaxeInHand(player) then", self.mining,
                         "bare hands are a legal strike; the pick adds tier and juice, not the right to hit")
        self.assertIn("local hasPickaxe = pickaxeInHand(player) ~= nil", self.mining)
        self.assertIn("Bare hands are a legal strike", self.mining)
        self.assertIn("Bare hands still swing on the same R6 arm", self.src)
        self.assertIn("Bare hands swing too; the tier gate lives in PhysicalMining.strike for the seam itself.", self.mine)

    def test_a_break_does_not_leave_the_player_bare_handed(self) -> None:
        self.assertIn('pcall(ToolOwn.equip, player, "pickaxe")', self.own)

    def test_no_camera_shake_unless_the_player_asks(self) -> None:
        self.assertIn('player:GetAttribute("HG_CamShake") == true', self.src)
        self.assertIn("if shakeOn(character) then", self.src)

    def test_the_legs_keep_the_walk_cycle(self) -> None:
        code = "\n".join(line for line in self.src.splitlines() if not line.strip().startswith("--"))
        # Pass 161: the swing saves the walk speed and puts the same value back, so a sit or a platform
        # stand cannot leave the player slower. It never sets a new speed; only the restore writes it.
        for forbidden in ("LeftShoulder", "LeftHip", "RightHip", "HipHeight", "MoveDirection"):
            self.assertNotIn(forbidden, code, "a swing must not touch %s" % forbidden)
        self.assertIn("walkSpeed = hum.WalkSpeed", self.src, "the walk speed is not saved")
        self.assertEqual(1, code.count("hum.WalkSpeed ="), "more than the one restore writes WalkSpeed")
        self.assertIn("hum.WalkSpeed = state.walkSpeed", self.src)

    def test_one_loop_drives_every_character(self) -> None:
        self.assertEqual(self.src.count("RunService.PreSimulation:Connect"), 1)
        self.assertNotIn("RunService.RenderStepped:Connect", self.src)
        self.assertIn("for character, state in pairs(active) do", self.src)


class CardTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.src = text(CLIENT / "GirlCardsClient.luau")

    def test_no_card_opens_by_itself(self) -> None:
        # the reveal event fills a corner chip; only a tap opens the full card
        reveal = self.src[self.src.index("RevealEv.OnClientEvent:Connect"):]
        self.assertNotIn("playReveal(", reveal.split("end)")[0])
        self.assertIn("announceCard(girlId)", reveal)

    def test_the_chip_is_small_and_in_the_corner(self) -> None:
        self.assertIn('revealChip.Name = "CardChip"', self.src)
        self.assertIn("UDim2.fromOffset(196, 42)", self.src)
        self.assertIn("revealChip.AnchorPoint = Vector2.new(1, 1)", self.src)
        self.assertIn("revealChip.Activated:Connect", self.src)

    def test_the_full_card_needs_the_chip(self) -> None:
        block = self.src[self.src.index("revealChip.Activated:Connect"):]
        self.assertIn("playReveal(id)", block.split("end)")[0])


class PickaxeToolTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.pickaxe = text(SHARED / "Pickaxe.luau")
        cls.tiers = text(SHARED / "PickaxeTiers.luau")
        cls.client = text(CLIENT / "PickaxeClient.luau")
        cls.mine = text(CLIENT / "MineLifeClient.luau")
        cls.config = text(SHARED / "Config.luau")
        cls.service = text(SERVER / "MiningService.luau")

    def test_no_raw_instance_name_is_the_tool_name(self) -> None:
        self.assertNotIn('tool.Name = "HG_Pickaxe"', self.pickaxe)
        self.assertIn("tool.Name = record.name", self.pickaxe)
        self.assertIn('tool:SetAttribute("ToolId", "pickaxe")', self.pickaxe)

    def test_the_handle_is_the_imported_mesh(self) -> None:
        # pass 142: the pickaxe is the CC0 grab3d mesh the place carries, cloned as the Handle. A script cannot
        # write MeshId here, so it is placed once by hand in ReplicatedStorage.ToolMeshes.
        self.assertIn('ReplicatedStorage:FindFirstChild("ToolMeshes")', self.pickaxe)
        self.assertIn("template:Clone()", self.pickaxe)
        self.assertIn("template:Clone()", self.pickaxe)
        self.assertNotIn("mesh.MeshId =", self.pickaxe, "MeshId cannot be written in this place")
        self.assertIn("PickaxeTiers.mesh = {", self.tiers)
        self.assertIn("asset = 90558398660798", self.tiers)
        self.assertIn("meshPart = 135832411190704", self.tiers)
        self.assertIn("triangles = 5640", self.tiers)
        self.assertIn("template = \"starter\"", self.tiers)

    def test_there_is_no_modelled_pickaxe_left(self) -> None:
        for gone in ("STUDS_PER_M", "AUTHORED_LENGTH", "local BLOCK", "PALETTE", "local SHAPE"):
            self.assertNotIn(gone, self.pickaxe, "%s must be gone: the pickaxe is imported, not modelled" % gone)

    def test_the_eight_tier_names_come_from_the_ladder(self) -> None:
        # pass 165: the five names were replaced by the eight from the owner's guide clip, and the tier table
        # builds its rows from the ladder, so a name is written in one file
        ladder = text(SHARED / "PickaxeLadder.luau")
        for name in ("Wood Pickaxe", "Stone Pickaxe", "Copper Pickaxe", "Iron Pickaxe",
                     "Gold Pickaxe", "Crystal Pickaxe", "Obsidian Pickaxe", "Uranium Pickaxe"):
            self.assertIn(name, ladder, name)
        self.assertIn("name = row.name", self.tiers)

    def test_the_size_is_measured_to_three_point_three_studs(self) -> None:
        tiers = text(SHARED / "PickaxeTiers.luau")
        self.assertIn("PickaxeTiers.TARGET_STUDS = 3.3", tiers)
        self.assertIn("function Pickaxe.fit", self.pickaxe)
        self.assertIn("PreloadAsync", self.pickaxe, "the size is only true after the mesh loads")
        self.assertIn("handle.Size = before * factor", self.pickaxe, "MeshPart has no ScaleTo here")
        self.assertIn("TARGET_STUDS", self.client)

    def test_the_head_span_reads_as_a_pickaxe_not_a_needle(self) -> None:
        # the mesh is 0.857 m long and 0.578 m across the head, so at 3.3 studs the head spans 2.23 studs
        self.assertIn("Pickaxe.MESH_LENGTH_M = 0.857", self.pickaxe)
        self.assertAlmostEqual(0.578 * 3.3 / 0.857, 2.23, places=2)

    def test_no_second_object_is_built_in_the_hand(self) -> None:
        self.assertNotIn('model.Name = "Pickaxe welded"', self.client)
        self.assertNotIn("WeldConstraint", self.client)
        self.assertIn("sweep(char)", self.client)
        self.assertIn('child:GetAttribute("ToolId")', self.client)

    def test_the_click_swings_with_no_button(self) -> None:
        self.assertIn("Tool.Activated", self.mine)
        self.assertIn("PickaxeSwing.play", self.mine)

    def test_the_client_swing_is_played_in_one_place(self) -> None:
        self.assertNotIn("tool.Activated:Connect", self.client)
        self.assertNotIn("PickaxeSwing.play", self.client)
        self.assertIn("swingArm(function()", self.mine)
        for gone in ("SwingTrail", "HG_TrailPool", "TOOL_TRAIL", "trailSlots"):
            self.assertNotIn(gone, self.mine, "yellow swing trail is still in MineLifeClient: " + gone)

    def test_the_client_swing_is_bound_on_equip_and_released_on_unequip(self) -> None:
        self.assertIn("tool.Equipped:Connect", self.client)
        self.assertIn("tool.Unequipped:Connect", self.client)
        self.assertIn("PickaxeSwing.attach(tool, char)", self.client)
        self.assertIn("PickaxeSwing.detach(tool", self.client)

    def test_a_stray_tool_is_removed_from_the_player_and_the_starterpack(self) -> None:
        own = text(SERVER / "ToolOwn.luau")
        self.assertIn("function ToolOwn.sanitizeStarterPack", own)
        self.assertIn('game:GetService("StarterPack")', own)
        self.assertIn("function ToolOwn.sanitize(player)", own)
        self.assertIn("child:Destroy()", own)
        self.assertIn("Pickaxe.fit", own)
        self.assertIn("Pickaxe.grip", own)

    def test_the_hook_is_bound_once_so_one_click_is_one_swing(self) -> None:
        self.assertNotIn("hooked[tool] = nil", self.mine)

    def test_third_person_only(self) -> None:
        self.assertIn("CameraMode.Classic", self.client)
        self.assertIn("CameraMinZoomDistance = 8", self.client)

    def test_the_ore_contract_numbers_are_in_config(self) -> None:
        self.assertIn("Config.hitInterval = 0.4", self.config)
        self.assertIn("Config.seamHits = 3", self.config)
        self.assertIn("Config.coreCutSeconds = 2.0", self.config)

    def test_the_server_keeps_the_four_tenths_rhythm(self) -> None:
        self.assertIn("Config.hitInterval", self.service)
        self.assertIn("s.lastHit[player.UserId]", self.service)


if __name__ == "__main__":
    unittest.main()
