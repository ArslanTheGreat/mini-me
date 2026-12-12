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

    def number(self, pattern: str) -> float:
        found = re.search(pattern, self.src)
        self.assertIsNotNone(found, pattern)
        return float(found.group(1))

    def test_the_swing_lands_inside_the_four_tenths_budget(self) -> None:
        duration = self.number(r"PickaxeSwing\.SWING_SECONDS = ([0-9.]+)")
        strike = self.number(r"PickaxeSwing\.STRIKE_AT = ([0-9.]+)")
        self.assertAlmostEqual(duration, 0.4, places=3)
        self.assertLess(strike, duration)

    def test_the_core_cut_is_two_seconds(self) -> None:
        self.assertAlmostEqual(self.number(r"PickaxeSwing\.CORE_SECONDS = ([0-9.]+)"), 2.0, places=3)

    def test_the_track_has_windup_arc_follow_snap_and_recover(self) -> None:
        swing = self.src[self.src.index("swing = {"): self.src.index("-- breaking:")]
        for marker in ("wind-up", "arc down", "follow-through", "snap back", "recover"):
            self.assertIn(marker, swing, marker)
        keys = [float(t) for t in re.findall(r"\{ t = ([0-9.]+), pose", swing)]
        self.assertGreaterEqual(len(keys), 5, "a five-pose track is the least that reads as a swing")
        self.assertEqual(keys, sorted(keys))

    def test_the_track_is_written_to_the_animation_channel(self) -> None:
        self.assertIn("shoulder.Transform", self.src, "Motor6D.Transform is the animation channel")
        # the rig C0 is set once, when the tool joint is made; no frame of the track writes it
        self.assertNotIn("shoulder.C0 =", self.src, "the old whole-arm tween must not come back")
        self.assertNotIn("joint.C0 = base", self.src)
        self.assertIn("stay untouched", self.src)

    def test_the_tool_has_its_own_motor6d(self) -> None:
        self.assertIn("HG_ToolJoint", self.src)
        self.assertIn("Motor6D", self.src)

    def test_the_third_swing_reads_as_the_break(self) -> None:
        self.assertIn("breaking = {", self.src)
        self.assertIn("held: this is the break", self.src)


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

    def test_the_handle_is_the_uploaded_mesh(self) -> None:
        self.assertIn("MeshPart", self.pickaxe)
        self.assertIn("mesh.MeshId =", self.pickaxe)

    def test_the_click_swings_with_no_button(self) -> None:
        self.assertIn("Tool.Activated", self.mine)
        self.assertIn("PickaxeSwing.play", self.mine)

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
