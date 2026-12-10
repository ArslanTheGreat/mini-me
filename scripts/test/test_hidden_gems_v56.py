"""v56 contract checks for Gem Muses, the gallery, companion and Build Brain."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
SHARED = PROJECT / "src" / "shared"
SERVER = PROJECT / "src" / "server"
CLIENT = PROJECT / "src" / "client"
TESTS = PROJECT / "tests"
SPECS = PROJECT / "assets" / "specs"
DOCS = ROOT / "docs"
BRAIN = ROOT / "brain"


class GemMusesV56Tests(unittest.TestCase):
    def test_version_and_modules_exist(self) -> None:
        configs = (SHARED / "Configs.luau").read_text(encoding="utf-8")
        self.assertIn("buildVersion = 59", configs)
        for path in (
            SHARED / "Muses.luau",
            SHARED / "MuseLayout.luau",
            SERVER / "MuseSummon.luau",
            TESTS / "Muses.spec.luau",
            TESTS / "MuseLayout.spec.luau",
            DOCS / "muses.md",
            SPECS / "muses.md",
            BRAIN / "ledger.json",
            BRAIN / "candidates.json",
            BRAIN / "README.md",
            ROOT / "scripts" / "brain.py",
        ):
            self.assertTrue(path.exists(), str(path))

    def test_muses_are_authored_and_cosmetic(self) -> None:
        text = (SHARED / "Muses.luau").read_text(encoding="utf-8")
        self.assertEqual(text.count('title = "'), 12)
        for name in (
            "mica",
            "sable",
            "cinder",
            "halcyon",
            "lumen",
            "vesper",
            "amara",
            "selene",
            "petra",
            "juno",
            "auric",
            "aster",
        ):
            self.assertIn(name, text)
        self.assertIn("THRESHOLDS: { number } = { 0, 3, 7, 12, 20, 30 }", text)
        self.assertIn("function Muses.add", text)
        self.assertIn("function Muses.rank", text)
        self.assertIn("function Muses.encode", text)
        self.assertIn("function Muses.decode", text)
        self.assertIn("no stat bonuses", text)
        self.assertNotIn("miningPower", text)
        self.assertNotIn("luckBonus", text)

        spec = (TESTS / "Muses.spec.luau").read_text(encoding="utf-8")
        self.assertIn("catalog contains twelve Muses", spec)
        self.assertIn("bond points are capped", spec.lower())
        self.assertIn("companion stays hidden at rank zero", spec)

    def test_boot_owns_muse_selection_and_bond_points(self) -> None:
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        for needle in (
            'require(Shared:WaitForChild("Muses"))',
            'action == "SetMuse"',
            "Persistence.set_muse(state, payload)",
            'player:SetAttribute("MuseId"',
            'player:SetAttribute("MuseData"',
            'player:SetAttribute("MuseRank"',
            'player:SetAttribute("MuseEvent"',
            "local function add_muse_bond",
            "Muses.add(before, 1)",
            "state.museBond[id] = after",
            "state.muse = gem.id",
            "if not state.muse then",
        ):
            self.assertIn(needle, boot)
        self.assertIn("muse: string?", boot)
        self.assertIn("museBond: { [string]: number }", boot)

    def test_persistence_is_schema_four_and_filters_tampering(self) -> None:
        text = (SHARED / "Persistence.luau").read_text(encoding="utf-8")
        for needle in (
            			"schemaVersion = 5",
            "muse: string?",
            "museBond: { [string]: number }",
            "function Persistence.set_muse",
            "muse = values.muse",
            "museBond = values.museBond",
            "Muses.max_points()",
            "values.muse = values.equipped",
        ):
            self.assertIn(needle, text)
        spec = (TESTS / "Persistence.spec.luau").read_text(encoding="utf-8")
        for needle in (
            			"schema four migrates to five",
            "bond points are capped",
            "undiscovered bonds are dropped",
            "choosing an unowned Muse is refused",
        ):
            self.assertIn(needle, spec)

    def test_gallery_and_companion_are_wired(self) -> None:
        main = (CLIENT / "Main.client.luau").read_text(encoding="utf-8")
        for needle in (
            'WaitForChild("Muses")',
            "MuseGalleryButton",
            'museModal.Name = "MuseGallery"',
            "THE GEM MUSES",
            "build_gallery",
            "make_portrait",
            "select_muse",
            '"SetMuse"',
            "show_muse_bond",
            "MuseEvent",
            "bondPips",
            "AllCollectionIds",
            "height - 56",
            "ScrollingFrame",
            "Muses.progress",
            "update_muse_header",
            "MuseLayout.for_viewport",
        ):
            self.assertIn(needle, main)
        boot = (SERVER / "Boot.luau").read_text(encoding="utf-8")
        self.assertIn("AllCollectionIds", boot)
        self.assertIn("Muses.album_ids", boot)
        self.assertIn('WaitForChild("MuseSummon")', boot)
        self.assertIn('action == "SummonMuse"', boot)
        hud = (CLIENT / "AbyssHUD.luau").read_text(encoding="utf-8")
        self.assertIn('FireServer("SummonMuse")', hud)
        self.assertIn('muse.Name = "SummonMuse"', hud)
        companion = (SERVER / "MuseSummon.luau").read_text(encoding="utf-8")
        for needle in (
            "GemMuseSummon",
            "MuseGirl.plan",
            "RunService.Heartbeat",
            "MuseId",
            "Muses.by_id",
            "MuseOwner",
            "MuseOrbit",
        ):
            self.assertIn(needle, companion)
        plates = (CLIENT / "MuseNameplates.luau").read_text(encoding="utf-8")
        self.assertIn('plate.Name = "MuseNameplate"', plates)
        self.assertIn("DescendantAdded", plates)

    def test_build_brain_is_checked_in_and_valid(self) -> None:
        script = (ROOT / "scripts" / "brain.py").read_text(encoding="utf-8")
        for needle in (
            "def check",
            "def score_candidate",
            "def report",
            "def decide",
            "def brief",
            "BLOCKED_HOSTS",
            "validate_url",
            "dangling evidence",
        ):
            self.assertIn(needle, script)
        ledger = json.loads((BRAIN / "ledger.json").read_text(encoding="utf-8"))
        candidates = json.loads((BRAIN / "candidates.json").read_text(encoding="utf-8"))
        self.assertEqual(ledger["schema"], 1)
        self.assertEqual(candidates["schema"], 1)
        self.assertGreaterEqual(len(ledger["entries"]), 16)
        ids = {entry["id"] for entry in ledger["entries"]}
        for entry in ledger["entries"]:
            if entry["kind"] == "research":
                self.assertTrue(entry["source"].startswith("https://"))
        for candidate in candidates["candidates"]:
            for evidence_id in candidate.get("evidence", []):
                self.assertIn(evidence_id, ids)
        self.assertTrue(any(candidate["id"] == "muse-bonds" and candidate["status"] == "shipped" for candidate in candidates["candidates"]))
        self.assertTrue((BRAIN / "STATE.md").exists())

    def test_docs_and_progress_claim_only_what_is_built(self) -> None:
        doc = (DOCS / "muses.md").read_text(encoding="utf-8")
        spec = (SPECS / "muses.md").read_text(encoding="utf-8")
        for text in (doc, spec):
            self.assertIn("schema 4", text.lower().replace("**", ""))
        for needle in ("Hero view", "Turnaround view", "Exploded structural view"):
            self.assertIn(needle, spec)
        self.assertIn("No Roblox Studio", doc)
        progress = json.loads((PROJECT / "progress.json").read_text(encoding="utf-8"))
        self.assertEqual(progress["build_version"], 59)
        self.assertTrue(any(feature["title"] == "Gem Muses" for feature in progress["features"]))
        self.assertTrue(any("v57" in note for note in progress["not_proven"]))
        readme = (PROJECT / "README.md").read_text(encoding="utf-8")
        self.assertIn("Version 57", readme)
        self.assertIn("Gem Muses", readme)
        self.assertIn("Build Brain", readme)


if __name__ == "__main__":
    unittest.main()
