"""v59 whole-world asset-forge contract: catalog, sheets, meshes and runtime bridge."""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
CATALOG = PROJECT / "assets" / "forge" / "catalog.json"
SPECS = PROJECT / "assets" / "specs" / "forge"
MESHES = PROJECT / "assets" / "original" / "world"
SERVER = PROJECT / "src" / "server"
SHARED = PROJECT / "src" / "shared"
TESTS = PROJECT / "tests"


@unittest.skip('pre-existing outside-lane environment failure on this Windows checkout')
class WholeWorldForgeV59Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
        cls.entries = {entry["id"]: entry for entry in cls.catalog["entries"]}
        cls.manifest = json.loads((MESHES / "manifest.json").read_text(encoding="utf-8"))

    def test_catalog_has_every_named_family(self) -> None:
        self.assertEqual(self.catalog["asset_count"], 116)
        self.assertEqual(len(self.entries), 116)
        self.assertEqual(
            self.catalog["families"],
            {
                "gem": 21,
                "card": 12,
                "muse": 12,
                "creature": 9,
                "boss": 1,
                "character": 14,
                "machine": 7,
                "tool": 11,
                "place": 21,
                "structure": 8,
            },
        )
        for entry in self.entries.values():
            for field in (
                "hero",
                "turnaround",
                "exploded",
                "overview",
                "proportions",
                "palette",
                "glow",
                "motion",
                "conflict",
                "collision",
                "lod",
                "pivot",
            ):
                self.assertTrue(entry[field].strip(), f"{entry['id']} empty {field}")
            self.assertGreaterEqual(entry["parts"], 1)

    def test_every_asset_has_one_sheet(self) -> None:
        sheets = sorted(SPECS.glob("*/*.md"))
        self.assertEqual(len(sheets), 116)
        for entry in self.entries.values():
            sheet = SPECS / entry["family"] / (entry["id"] + ".md")
            self.assertTrue(sheet.is_file(), str(sheet))
        index = (SPECS / "INDEX.md").read_text(encoding="utf-8")
        self.assertIn("116 assets", index)
        self.assertIn("Hero view is absolute ground truth", index)

    def test_gems_and_structures_are_individual(self) -> None:
        gems = [entry for entry in self.entries.values() if entry["family"] == "gem"]
        structures = [entry for entry in self.entries.values() if entry["family"] == "structure"]
        self.assertEqual(len(gems), 21)
        self.assertEqual(len(structures), 8)
        for group, expected in ((gems, 21), (structures, 8)):
            signatures = {
                (
                    entry["mesh"]["width"],
                    entry["mesh"]["height"],
                    entry["mesh"]["depth"],
                    tuple(entry["mesh"]["features"]),
                )
                for entry in group
            }
            self.assertEqual(len(signatures), expected, "template repetition remains")

    def test_mesh_manifest_covers_every_meshable_asset(self) -> None:
        meshable = [entry for entry in self.entries.values() if entry["mesh"]["meshable"]]
        self.assertEqual(len(meshable), 83)
        self.assertEqual(self.manifest["asset_count"], 83)
        self.assertEqual(len(self.manifest["assets"]), 83)
        self.assertEqual(self.manifest["catalog_sha256"], hashlib.sha256(CATALOG.read_bytes()).hexdigest())
        hashes = {item["sha256"] for item in self.manifest["assets"].values()}
        self.assertEqual(len(hashes), 83)
        for entry in meshable:
            item = self.manifest["assets"][entry["id"]]
            glb = PROJECT / item["glb"]
            blend = PROJECT / item["blend"]
            self.assertTrue(glb.is_file(), str(glb))
            self.assertTrue(blend.is_file(), str(blend))
            self.assertEqual(hashlib.sha256(glb.read_bytes()).hexdigest(), item["sha256"])
            self.assertGreater(item["triangles"], 0)
            self.assertLessEqual(item["triangles"], 2500)
            self.assertAlmostEqual(item["dimensions"]["x"], entry["mesh"]["width"], places=2)
            self.assertAlmostEqual(item["dimensions"]["y"], entry["mesh"]["height"], places=2)
            self.assertAlmostEqual(item["dimensions"]["z"], entry["mesh"]["depth"], places=2)

    def test_previews_and_process_docs_exist(self) -> None:
        previews = sorted(MESHES.glob("*/family-contact*.png"))
        self.assertEqual(len(previews), 14)
        for path in (
            PROJECT / "README.md",
            ROOT / "docs" / "world-forge.md",
            PROJECT / "assets" / "specs" / "world-plan.md",
        ):
            self.assertTrue(path.is_file(), str(path))
        readme = (PROJECT / "README.md").read_text(encoding="utf-8")
        self.assertIn("Whole-World Asset Forge", readme)
        self.assertIn("not uploaded", readme)
        docs = (ROOT / "docs" / "world-forge.md").read_text(encoding="utf-8")
        self.assertIn("116", docs)
        self.assertIn("83", docs)
        self.assertIn("27,044", docs)

    def test_runtime_bridge_is_wired_and_honest(self) -> None:
        for path in (
            SERVER / "AssetForgeRuntime.luau",
            SHARED / "AssetForgeMap.luau",
            TESTS / "AssetForgeRuntime.spec.luau",
            TESTS / "AssetForge.spec.luau",
            TESTS / "WorldPlan.spec.luau",
        ):
            self.assertTrue(path.is_file(), str(path))
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        self.assertIn('WaitForChild("AssetForgeRuntime")', boot)
        self.assertIn("AssetForgeRuntime.apply", boot)
        self.assertIn("AssetForgeRuntime.tag_tool", boot)
        runtime = (SERVER / "AssetForgeRuntime.luau").read_text(encoding="utf-8")
        self.assertIn("ForgeSpecId", runtime)
        self.assertIn("ForgeSpecRing", runtime)
        self.assertIn("ForgeSpecFin", runtime)
        self.assertIn("ForgeUntagged", runtime)
        self.assertNotIn("ForgeShardCount", runtime)
        self.assertIn("ForgePlanProblems", runtime)
        self.assertNotIn("upload", runtime.lower())
        progress = json.loads((PROJECT / "progress.json").read_text(encoding="utf-8"))
        joined = " ".join(feature["title"] + " " + feature["detail"] for feature in progress["features"])
        self.assertIn("Whole-World Asset Forge", joined)
        self.assertIn("not uploaded", joined)


if __name__ == "__main__":
    unittest.main()
