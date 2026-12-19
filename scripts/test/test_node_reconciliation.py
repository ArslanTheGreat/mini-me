"""Repo-only reconciliation of `Config.nodes` with the 23 W02/W03 ore nodes.

No saved W02, W03 or current BETA export is in this workspace, so the 23 place nodes cannot
be proven here.  This test guards two things: `Config.nodes` is still the legacy four-kind
table its readers expect (unchanged until a Studio read lands), and `docs/ore-grades.md`
keeps the full 23-row candidate list, its disagreements and the exact missing read.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SRC = BETA / "src"
CONFIG = SRC / "shared" / "Config.luau"
MINING = SRC / "shared" / "Mining.luau"
PHYSICAL = SRC / "server" / "PhysicalMining.luau"
ORE_NODES = SRC / "server" / "OreNodes.luau"
DOC = ROOT / "docs" / "ore-grades.md"
OLD_EXTRACT = BETA / "extracted" / "datamodel.json"
VILLAGE_EXTRACT = BETA / "extracted" / "village" / "village-datamodel.json"
VILLAGE_CONFIG = BETA / "extracted" / "village" / "scripts" / "33_ReplicatedStorage__Shared__Config.luau"

NODES = {
    "Workspace.HG_Ore_W02.HG_Ore_W02_01": ("W02", "I"),
    "Workspace.HG_Ore_W02.HG_Ore_W02_02": ("W02", "II"),
    "Workspace.HG_Ore_W02.HG_Ore_W02_03": ("W02", "II"),
    "Workspace.HG_Ore_W02.HG_Ore_W02_04": ("W02", "III"),
    "Workspace.HG_Ore_W02.HG_Ore_W02_05": ("W02", "IV"),
    "Workspace.HG_Ore_W02.HG_Ore_W02_06": ("W02", "V"),
    "Workspace.HG_Mushroom_Ore.HG_Mushroom_01": ("W02", "III"),
    "Workspace.HG_Mushroom_Ore.HG_Mushroom_03": ("W02", "IV"),
    "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_01": ("W02", "I"),
    "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_03": ("W02", "I"),
    "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_05": ("W02", "I"),
    "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_06": ("W02", "I"),
    "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_08": ("W02", "I"),
    "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_10": ("W02", "I"),
    "Workspace.HG_Ore_W03.HG_Ore_W03_01": ("W03", "I"),
    "Workspace.HG_Ore_W03.HG_Ore_W03_02": ("W03", "II"),
    "Workspace.HG_Ore_W03.HG_Ore_W03_03": ("W03", "II"),
    "Workspace.HG_Ore_W03.HG_Ore_W03_04": ("W03", "III"),
    "Workspace.HG_Ore_W03.HG_Ore_W03_05": ("W03", "IV"),
    "Workspace.HG_Ore_W03.HG_Ore_W03_06": ("W03", "V"),
    "Workspace.HG_Geodes.HG_Geode_01": ("W03", "III"),
    "Workspace.HG_Geodes.HG_Geode_03": ("W03", "III"),
    "Workspace.HG_Geodes.HG_Geode_08": ("W03", "III"),
}

ROW_RE = re.compile(
    r"^\|\s*(\d{1,2})\s*\|\s*(W02|W03)\s*\|\s*`([^`]+)`\s*\|\s*(I|II|III|IV|V)\s*\|",
    re.MULTILINE,
)


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class ConfigNodesShapeTest(unittest.TestCase):
    def test_config_nodes_is_still_the_four_kind_table(self) -> None:
        config = text(CONFIG)
        self.assertIn("Config.nodes = {", config)
        block = config.split("Config.nodes = {", 1)[1].split("\n}", 1)[0]
        kinds = re.findall(r"^\t(\w+) = \{", block, re.MULTILINE)
        self.assertEqual(kinds, ["tutorial", "tier1", "tier2", "seam"])
        self.assertEqual(block.count("hits = 3"), 4)
        for node_name in ("HG_Ore_", "HG_Geode", "HG_Mushroom", "Grade", "stone"):
            self.assertNotIn(node_name, block, "Config.nodes is a kind table, not a per-node list")

    def test_consumers_still_read_config_nodes_by_kind(self) -> None:
        self.assertIn("local def = Config.nodes[kind]", text(MINING))
        physical = text(PHYSICAL)
        # Pickaxe pass 36 round 12 (a3bbe152) guards a non-table Config.nodes before popCore reads it.
        self.assertIn("local def = kind and Config.nodes and Config.nodes[kind] or nil", physical)
        self.assertIn("Config.nodes.tutorial.regrow", physical)
        ore = text(ORE_NODES)
        self.assertIn('if node:GetAttribute("SeamTier") == nil then', ore)
        self.assertIn('node:SetAttribute("SeamTier", "seam")', ore)


class CandidateListTest(unittest.TestCase):
    def test_doc_lists_all_23_nodes_with_letters(self) -> None:
        rows = ROW_RE.findall(text(DOC))
        self.assertEqual(len(rows), 23, "docs/ore-grades.md must keep the 23-row candidate table")
        self.assertEqual([int(number) for number, _, _, _ in rows], list(range(1, 24)))
        found = {name: (map_name, letter) for _, map_name, name, letter in rows}
        self.assertEqual(found, NODES)
        self.assertEqual(len(found), 23)
        self.assertEqual(sum(1 for map_name, _ in found.values() if map_name == "W02"), 14)
        self.assertEqual(sum(1 for map_name, _ in found.values() if map_name == "W03"), 9)

    def test_doc_keeps_the_disagreements_and_the_missing_read(self) -> None:
        doc = text(DOC)
        flat = re.sub(r"\s+", " ", doc)
        self.assertIn("## The 23-node reconciliation", doc)
        self.assertIn("Status: the 23 nodes cannot be proven from workspace data", flat)
        self.assertIn("Config.nodes` is unchanged", flat)
        self.assertIn("6 Outcrop, 2 mushrooms, 3 geodes and 12 new = 23 nodes", flat)
        self.assertIn("do not grade a deep or `ServerStorage` node while the mine is parked", flat)
        self.assertIn("Nothing here has run", flat)
        # pass 153 moved positions versus the old placement file
        self.assertIn("17.8, -24.3, -436.1", flat)
        self.assertIn("9.4, -59.6, -494.1", flat)
        self.assertIn("10.1, -25.5, -417.6", flat)
        self.assertIn("5.1, -62.1, -489.8", flat)
        # the exact Studio read that would unblock the code table
        for token in (
            "107283362385679",
            "86033568702773",
            "102583151469622",
            "GradeNumber",
            "SeamTier",
            "DamageStage",
            "Trigger",
            "ServerStorage.HG_Ore_Nodes",
            "ServerStorage.HG_OreNodes",
            "Workspace.HG_DeepHall_C.HG_Ore_Deep",
            "BETA_Nodes",
            "JSON export",
        ):
            self.assertIn(token, doc, f"missing Studio read token: {token}")


class ExtractedPlaceTest(unittest.TestCase):
    def test_the_two_extracts_hold_only_the_12_town_nodes(self) -> None:
        old = json.loads(text(OLD_EXTRACT))
        self.assertEqual(str(old["placeId"]), "103313615111046")
        self.assertEqual(old["extractedAt"], "2026-12-10T22:43:07Z")
        self.assertEqual(len(old["parts"]), 82)
        old_node_names = [
            part["name"]
            for part in old["parts"]
            if part["name"].startswith("Node_")
            or "HG_Ore" in part["name"]
            or "HG_Mushroom" in part["name"]
            or "HG_Geode" in part["name"]
        ]
        self.assertEqual(old_node_names, [])

        village = json.loads(text(VILLAGE_EXTRACT))
        self.assertEqual(str(village["placeId"]), "102583151469622")
        self.assertEqual(village["extractedAt"], "2026-12-10T23:13:02Z")
        self.assertEqual(len(village["parts"]), 18509)
        node_parts = [part for part in village["parts"] if part["name"].startswith("Node_")]
        self.assertEqual(len(node_parts), 12)
        self.assertEqual(
            sorted(part["name"] for part in node_parts),
            sorted(
                ["Node_T0_Tutorial"]
                + [f"Node_T1_{index}" for index in range(1, 7)]
                + ["Node_T2_1", "Node_T2_2"]
                + [f"Node_Seam_{index}" for index in range(1, 4)]
            ),
        )
        for part in node_parts:
            self.assertTrue(part["path"].startswith("Workspace/HG_Town_G0/F_SunlitLedge/"), part["path"])
        names = {part["name"] for part in village["parts"]}
        for candidate in NODES:
            short = candidate.rsplit(".", 1)[-1]
            self.assertNotIn(short, names, f"{short} is not in the 2026-12-10 BETA export")
        self.assertFalse(any("HG_Ore_W" in name or "HG_Geode" in name or "HG_Mushroom" in name for name in names))

    def test_the_extracted_beta_config_is_older_than_the_repo_config(self) -> None:
        extracted = text(VILLAGE_CONFIG)
        self.assertIn("Config.version = 'beta-0.1'", extracted)
        self.assertIn("tier1 = { hits = 2, regrow = 45, pick = 1 }", extracted)
        self.assertIn("tier2 = { hits = 4, regrow = 60, pick = 2 }", extracted)
        repo = text(CONFIG)
        self.assertIn("tier1 = { hits = 3, regrow = 45, pick = 1 }", repo)
        self.assertIn("tier2 = { hits = 3, regrow = 60, pick = 2 }", repo)


if __name__ == "__main__":
    unittest.main()
