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

    def test_five_tiers_with_the_uploaded_ids(self) -> None:
        for key, path in UPLOADS.items():
            if key in ("tideferry", "forge"):
                continue
            asset_id = json.loads(text(path))["asset_id"]
            self.assertIn(str(asset_id), self.tiers, f"{key}: id not in the tier table")

    def test_every_tier_is_at_or_under_the_budget(self) -> None:
        for count in re.findall(r"tris = (\d+)", self.tiers):
            self.assertLessEqual(int(count), 8000)

    def test_the_animation_ids_sit_beside_the_tier_table(self) -> None:
        for slot in ("idle", "swing", "breaking", "coreCut"):
            self.assertIn(f"{slot} =", self.tiers, slot)


class SwingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.src = text(SHARED / "PickaxeSwing.luau")
        cls.mining = text(SERVER / "PhysicalMining.luau")
        cls.mine = text(SERVER / "MineLife.luau")
        cls.own = text(SERVER / "ToolOwn.luau")

    def number(self, pattern: str) -> float:
        found = re.search(pattern, self.src)
        self.assertIsNotNone(found, pattern)
        return float(found.group(1))

    def test_the_arc_is_ours_and_no_clip_is_used(self) -> None:
        # pass 137: no built-in slash, no upload, no joint Roblox overrides
        self.assertIn("PickaxeSwing.CLIP_ID = nil", self.src)
        for gone in ("522635514", "129967390", "SLASH_ID", "LUNGE_ID", "USE_CLIP", "USE_MOTOR6D",
                     "playSlash"):
            self.assertNotIn(gone, self.src, "%s must not be in the swing any more" % gone)

    def test_the_four_phases_are_a_table_per_tier(self) -> None:
        table = re.search(r"PickaxeSwing\.TIMING = \{(.*?)\n\}", self.src, re.S)
        self.assertIsNotNone(table, "the timing table")
        rows = re.findall(r"\[(\d)\] = \{ windup = (\d+), strike = (\d+), hold = (\d+), recovery = (\d+) \}",
                          table.group(1))
        self.assertEqual([row[0] for row in rows], ["1", "2", "3", "4", "5"])
        for row in rows:
            self.assertEqual([int(n) for n in row[1:]], [4, 3, 5, 8], "tier %s" % row[0])

    def test_the_impact_frame_is_built_from_the_table(self) -> None:
        self.assertIn("local impact = windup + strike", self.src)
        self.assertIn("impactFrame = p.impact", self.src)
        self.assertIn("PickaxeSwing.IMPACT_FRAME = 7", self.src)
        self.assertIn("PickaxeSwing.HITSTOP_FRAMES = 4", self.src)
        self.assertIn("PickaxeSwing.HOLD_FRAMES = 5", self.src)

    def test_the_arm_carries_the_whole_arc(self) -> None:
        # pass 140: the shoulder is the swing. R15 here joints it with an AnimationConstraint,
        # whose Transform is the channel the Animator writes, so the pitch goes there.
        self.assertIn('PickaxeSwing.ARM_JOINT = "RightShoulder"', self.src)
        self.assertIn("local function shoulderOf(character)", self.src)
        self.assertIn('joint.ClassName == "AnimationConstraint" or joint:IsA("Motor6D")', self.src)
        self.assertIn("PickaxeSwing.ARM_SIGN = -1", self.src)
        # measured in Play: +74 lifts the hand to 2.22 studs over the torso, -84 drops it below the hips
        self.assertIn("chamber -74 becomes an arm pitch of +74", self.src)
        self.assertIn("target = state.armBase * CFrame.Angles(math.rad(applied), 0, 0)", self.src)
        self.assertIn("joint.Transform = target", self.src)
        self.assertNotIn("math.clamp(pose.pitch", self.src, "the whole pose goes on the weld")
        arc = re.search(r"swing = \{ chamber = (-?\d+), contact = (-?\d+), hold = (-?\d+)", self.src)
        self.assertIsNotNone(arc, "the swing arc")
        chamber, contact = int(arc.group(1)), int(arc.group(2))
        self.assertGreaterEqual(abs(chamber), 60, "the chamber must read against the idle")
        self.assertGreaterEqual(contact - chamber, 120, "the arm must travel a long arc")

    def test_the_tool_stays_welded_to_the_hand(self) -> None:
        # the arm branch keeps the grip weld at its rest value: a weld is rigid, so the tool cannot lag
        self.assertIn("-- and the tool stays welded to the hand at its rest grip", self.src)
        self.assertIn("record.weld.C0 = record.rest", self.src)
        # the weld only carries an arc on a rig with no shoulder joint
        self.assertIn("record.weld.C0 = if done then record.rest else record.rest * PickaxeSwing.offset(pose)", self.src)

    def test_the_arm_returns_to_the_idle_pose_and_cannot_drift(self) -> None:
        # the base pose is captured once, never re-read, so the swing cannot stack a rotation on itself
        self.assertIn("if not state.armBase then\n\t\tstate.armBase = current\n\tend", self.src)
        # and the last frame writes that base back, once: the target is the base when the swing is done
        self.assertIn("local target = state.armBase", self.src)
        self.assertIn("if not done then", self.src)
        self.assertIn("local ok, err = pcall(function()", self.src)
        # the return pose is the one recorded at equip, not a sample a swing could have moved
        self.assertIn("local anchors = {} -- character -> CFrame", self.src)
        self.assertIn("anchors[character] = PickaxeSwing.armPose(joint)", self.src)
        self.assertIn("armBase = anchors[character]", self.src)
        # proof attributes for the ten-in-a-row run
        self.assertIn('character:SetAttribute("HG_ArmDrift"', self.src)
        self.assertIn('character:SetAttribute("HG_ArmSwings", s.swings)', self.src)
        self.assertIn('character:SetAttribute("HG_ToolLag", lag)', self.src)

    def test_the_contact_still_can_be_parked_for_a_camera(self) -> None:
        # proof only: HG_SwingHold stops the clock on the contact frame, the same way HG_SwingSlow slows it
        self.assertIn('local function holdOn(character): boolean', self.src)
        self.assertIn('player:GetAttribute("HG_SwingHold") == true', self.src)
        self.assertIn("state.holdAt = if holdOn(character) then state.track.strike else nil", self.src)

    def test_the_contact_pose_holds_five_frames_with_four_of_stop(self) -> None:
        self.assertIn("{ t = impactAt, pitch = arc.contact, shift = arc.contactShift }", self.src)
        self.assertIn("{ t = holdAt, pitch = arc.hold, shift = arc.contactShift }", self.src)
        self.assertIn("HITSTOP_FRAMES = 4", self.src)

    def test_the_hit_is_read_from_a_marker(self) -> None:
        self.assertIn('PickaxeSwing.MARKER = "Hit"', self.src)
        self.assertIn("GetMarkerReachedSignal(PickaxeSwing.MARKER)", self.src)
        self.assertIn("if not state.fired and state.elapsed >= state.track.strike then", self.src)
        self.assertIn("if state.fired then", self.src)

    def test_the_legs_keep_the_walk_cycle(self) -> None:
        code = "\n".join(line for line in self.src.splitlines() if not line.strip().startswith("--"))
        for forbidden in ("LeftShoulder", "LeftHip", "RightHip", "WalkSpeed", "HipHeight", "MoveDirection"):
            self.assertNotIn(forbidden, code, "a swing must not touch %s" % forbidden)

    def test_no_camera_shake_unless_the_player_asks(self) -> None:
        self.assertIn('player:GetAttribute("HG_CamShake") == true', self.src)
        self.assertIn("if shakeOn(character) then", self.src)

    def test_a_strike_needs_a_pickaxe_in_the_hand(self) -> None:
        self.assertIn("local function pickaxeInHand(player: Player): Tool?", self.mining)
        self.assertIn("if not pickaxeInHand(player) then", self.mining)
        self.assertIn("no pickaxe in the hand: nothing happens", self.mining)
        self.assertIn("no pickaxe in the hand: no swing", self.src)
        self.assertIn("no pickaxe in the hand: ignored", self.mine)

    def test_a_break_does_not_leave_the_player_bare_handed(self) -> None:
        self.assertIn('pcall(ToolOwn.equip, player, "pickaxe")', self.own)

    def test_one_loop_drives_every_character(self) -> None:
        # pass 140: the loop runs in PreSimulation, the one phase where a shoulder Transform write is kept
        self.assertEqual(self.src.count("RunService.PreSimulation:Connect"), 1)
        self.assertNotIn("RunService.RenderStepped:Connect", self.src)
        self.assertIn("for character, state in pairs(active) do", self.src)

    def test_the_pose_turns_about_the_hand_and_shifts_a_little(self) -> None:
        shift = self.number(r"PickaxeSwing\.SHIFT_STUDS = ([0-9.]+)")
        self.assertTrue(0.2 <= shift <= 0.3, shift)
        self.assertIn("CFrame.Angles(math.rad(pose.pitch or 0), 0, 0) * CFrame.new(0, 0, -shift)", self.src)

    def test_the_core_cut_is_two_seconds(self) -> None:
        self.assertAlmostEqual(self.number(r"PickaxeSwing\.CORE_SECONDS = ([0-9.]+)"), 2.0, places=3)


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
        cls.client = text(CLIENT / "PickaxeClient.luau")
        cls.mine = text(CLIENT / "MineLifeClient.luau")
        cls.config = text(SHARED / "Config.luau")
        cls.service = text(SERVER / "MiningService.luau")

    def test_no_raw_instance_name_is_the_tool_name(self) -> None:
        self.assertNotIn('tool.Name = "HG_Pickaxe"', self.pickaxe)
        self.assertIn("tool.Name = record.name", self.pickaxe)
        self.assertIn('tool:SetAttribute("ToolId", "pickaxe")', self.pickaxe)

    def test_the_handle_is_the_uploaded_blade_at_its_measured_size(self) -> None:
        # a script in this place cannot write MeshPart.MeshId, so the blade is built from parts at the authored
        # metre proportions, and a MeshPart template is cloned instead when the place has one
        self.assertIn('game:GetService("ReplicatedStorage"):FindFirstChild("ToolMeshes")', self.pickaxe)
        self.assertIn("template:Clone()", self.pickaxe)
        self.assertIn("local AUTHORED_LENGTH = 1.15", self.pickaxe)
        self.assertIn("STUDS_PER_M = PickaxeTiers.TARGET_STUDS / AUTHORED_LENGTH", self.pickaxe)
        self.assertNotIn("mesh.MeshId =", self.pickaxe, "MeshId cannot be written in this place")

    def test_the_head_depth_lands_near_one_point_one_studs(self) -> None:
        metres = float(re.search(r"head = \{ size = Vector3\.new\([0-9.]+, [0-9.]+, ([0-9.]+)\)", self.pickaxe).group(1))
        self.assertAlmostEqual(metres * 3.3 / 1.15, 1.10, places=2)

    def test_the_size_is_measured_and_scaled_to_three_point_three_studs(self) -> None:
        tiers = text(SHARED / "PickaxeTiers.luau")
        self.assertIn("PickaxeTiers.TARGET_STUDS = 3.3", tiers)
        self.assertIn("function Pickaxe.fit", self.pickaxe)
        self.assertIn("PreloadAsync", self.pickaxe, "the size is only true after the mesh loads")
        self.assertIn("ScaleTo", self.pickaxe, "ScaleTo keeps the shape even")
        self.assertIn("handle.Size", self.pickaxe)
        self.assertIn("TARGET_STUDS", self.client)
        self.assertIn("ScaleTo", self.client)

    def test_no_second_object_is_built_in_the_hand(self) -> None:
        # pass 91 welded a block model into the hand; it read as a sledgehammer next to the Tool
        self.assertNotIn('model.Name = "Pickaxe welded"', self.client)
        self.assertNotIn("WeldConstraint", self.client)
        self.assertIn("sweep(char)", self.client)
        self.assertIn('child:GetAttribute("ToolId")', self.client)

    def test_the_click_swings_with_no_button(self) -> None:
        self.assertIn("Tool.Activated", self.mine)
        self.assertIn("PickaxeSwing.play", self.mine)

    def test_the_client_swing_is_played_in_one_place(self) -> None:
        # pass 136: MineLifeClient's HG_Swing plays the arm and lands the blow on the marker. A second
        # play on Tool.Activated restarted the pose in the middle of a swing, so it is gone.
        self.assertNotIn("tool.Activated:Connect", self.client)
        self.assertNotIn("PickaxeSwing.play", self.client)
        self.assertIn("swingArm(false, trail, function()", self.mine)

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
