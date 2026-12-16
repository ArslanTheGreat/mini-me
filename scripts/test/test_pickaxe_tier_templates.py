"""The pickaxe tier-to-template mapping, offline.

`PickaxeLadder` is the only truth: each rung's `borrow` names the MeshPart under
`ReplicatedStorage.ToolMeshes` that the rung clones, and `OWNED_META` carries that mesh's triangles and GLB.
`PickaxeTiers.tiers` reads both, `Pickaxe.build` stamps the template on the tool, and `ToolOwn` rebuilds the
pickaxe when `BETA_Pick` or the borrowed template changes so the new blade reaches the hand.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SHARED = BETA / "src" / "shared"
SERVER = BETA / "src" / "server"
LADDER = (SHARED / "PickaxeLadder.luau").read_text(encoding="utf-8")
TIERS = (SHARED / "PickaxeTiers.luau").read_text(encoding="utf-8")
PICKAXE = (SHARED / "Pickaxe.luau").read_text(encoding="utf-8")
TOOLOWN = (SERVER / "ToolOwn.luau").read_text(encoding="utf-8")
ASSET_IDS = (ROOT / "projects" / "hidden-gems" / "assets" / "ASSET-IDS.md").read_text(encoding="utf-8")

ROW = re.compile(
    r'\{ key = "(\w+)", name = "([^"]+)", price = (\d+), glimmer = (\d+), speed = ([\d.]+), '
    r'gap = ([\d.]+), glow = \{ (\d+), (\d+), (\d+) \}, borrow = "(\w+)" \}'
)
WANT_BORROW = {
    "wood": "starter",
    "stone": "starter",
    "copper": "steel",
    "iron": "steel",
    "gold": "titanium",
    "crystal": "titanium",
    "obsidian": "obsidian",
    "uranium": "void",
}
WANT_IDS = {
    "starter": 86947868246397,
    "steel": 140627048036560,
    "titanium": 90872020148274,
    "obsidian": 118844165238489,
    "void": 112812882707286,
}


def rows() -> list[dict]:
    return [{"key": m.group(1), "borrow": m.group(10)} for m in ROW.finditer(LADDER)]


def owned_meshes() -> dict[str, int]:
    block = re.search(r"PickaxeLadder\.OWNED_MESHES = \{(.*?)\}", LADDER, re.S).group(1)
    return {key: int(value) for key, value in re.findall(r"(\w+) = (\d+),", block)}


def owned_meta() -> dict[str, tuple[int, str]]:
    block = re.search(r"PickaxeLadder\.OWNED_META = \{(.*?)\n\}", LADDER, re.S).group(1)
    return {
        key: (int(tris), glb)
        for key, tris, glb in re.findall(r'(\w+) = \{ tris = (\d+), glb = "([^"]+)" \}', block)
    }


def asset_rows() -> dict[int, tuple[int, str]]:
    found = {}
    for line in ASSET_IDS.splitlines():
        if not line.startswith("| ") or "`" not in line:
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != 6:
            continue
        asset = cells[2].strip("`")
        if not asset.isdigit():
            continue
        found[int(asset)] = (int(cells[3]), cells[5].strip("`"))
    return found


class TierTemplateTest(unittest.TestCase):
    def test_each_rung_names_its_borrowed_template(self) -> None:
        got = {row["key"]: row["borrow"] for row in rows()}
        self.assertEqual(WANT_BORROW, got, "wood/stone -> starter, copper/iron -> steel, gold/crystal -> titanium, obsidian -> obsidian, uranium -> void")
        self.assertEqual(sorted(WANT_BORROW), sorted(got))

    def test_tier_rows_read_borrow_and_its_mesh_metadata_from_the_ladder(self) -> None:
        self.assertIn("local borrow = row.borrow", TIERS)
        self.assertIn("local ownedMesh = Ladder.OWNED_MESHES[borrow]", TIERS)
        self.assertIn("local meta = Ladder.OWNED_META[borrow]", TIERS)
        for phrase in (
            "template = borrow,",
            "mesh = ownedMesh,",
            "meshPart = ownedMesh,",
            "tris = meta.tris,",
            "glb = meta.glb,",
            "borrow = borrow,",
            "borrowMesh = ownedMesh,",
        ):
            self.assertIn(phrase, TIERS, phrase)
        self.assertNotIn("template = MESH.template", TIERS, "the old shared starter template must not come back")
        self.assertNotIn("borrowMesh = Ladder.OWNED_MESHES[row.borrow],", TIERS,
                         "the row should carry the borrow's own mesh, not a second lookup")
        self.assertIn("for i, row in ipairs(Ladder.rows) do", TIERS)

    def test_owned_mesh_ids_and_metadata_match_asset_ids(self) -> None:
        owned = owned_meshes()
        meta = owned_meta()
        records = asset_rows()
        self.assertEqual(WANT_IDS, owned)
        self.assertEqual(set(owned), set(meta), "every owned mesh needs metadata")
        for key, mesh_id in owned.items():
            self.assertIn(mesh_id, records, f"{key}: id {mesh_id} has no ASSET-IDS row")
            tris, glb = records[mesh_id]
            self.assertEqual((tris, glb), meta[key], f"{key}: metadata differs from ASSET-IDS.md")
            self.assertTrue((ROOT / glb).is_file(), f"{key}: {glb} is missing")
        self.assertIn("function PickaxeLadder.metaFor(borrow: string)", LADDER)

    def test_pickaxe_build_clones_the_borrowed_template_and_stamps_it(self) -> None:
        self.assertIn('local name = record.template or "starter"', PICKAXE)
        self.assertIn('local templateName = tostring(record.template or "starter")', PICKAXE)
        self.assertIn('tool:SetAttribute("MeshTemplate", templateName)', PICKAXE)
        self.assertIn('"mesh template ReplicatedStorage.ToolMeshes." .. templateName', PICKAXE)

    def test_toolown_rebuilds_on_beta_pick_or_template_change_before_equip(self) -> None:
        self.assertIn("local function pickaxeCurrent(player, id, tool)", TOOLOWN)
        check = TOOLOWN[TOOLOWN.index("local function pickaxeCurrent"):TOOLOWN.index("local function wantedIds")]
        for phrase in (
            "Pickaxe.tierFor(player:GetAttribute(\"BETA_Pick\")) or \"wood\"",
            "tool:GetAttribute(\"Tier\") ~= tier",
            "tool.Name ~= toolName(id, player)",
            "local record = pickaxeRecord(tier)",
            "local wanted = record and record.template",
            "tool:GetAttribute(\"MeshTemplate\")",
            "tool:GetAttribute(\"HandleKind\")",
        ):
            self.assertIn(phrase, check, phrase)
        sync = TOOLOWN[TOOLOWN.index("function ToolOwn.sync(player)"):TOOLOWN.index("-- the tool a player actually has in hand")]
        self.assertIn("current = pickaxeCurrent(player, id, existing)", sync)
        equip = TOOLOWN[TOOLOWN.index("function ToolOwn.equip(player, id)"):TOOLOWN.index("local started = false")]
        self.assertIn("tool and id == \"pickaxe\" and not pickaxeCurrent(player, id, tool)", equip)
        self.assertIn("ToolOwn.sync(player)", equip)
        self.assertLess(equip.index("pickaxeCurrent(player, id, tool)"), equip.index("ToolOwn.sync(player)"),
                        "a stale pickaxe is rebuilt before it is equipped")
        handler = TOOLOWN[TOOLOWN.index('player:GetAttributeChangedSignal("BETA_Pick"):Connect(function()'):]
        handler = handler[:handler.index("end)")]
        self.assertLess(handler.index("ToolOwn.sync(player)"), handler.index("handPickaxe(player)"),
                        "a BETA_Pick change rebuilds the pick before it is handed back")


if __name__ == "__main__":
    unittest.main()
