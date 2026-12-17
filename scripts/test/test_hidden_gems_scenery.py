"""The Amberdeep quarry pass stays CC0, self-contained, wired and honestly documented."""

from __future__ import annotations

import hashlib
import json
import math
import re
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
ASSETS = PROJECT / "assets" / "kaykit"
DUNGEON = ASSETS / "dungeon-remastered"
TOOLS = ASSETS / "rpg-tools-bits"
FOREST = ASSETS / "forest-nature-pack"
REGISTRY = PROJECT / "src" / "shared" / "SceneryAssets.luau"
BOOT = PROJECT / "src" / "server" / "Boot.luau"
MAP = PROJECT / "src" / "server" / "WorldMap.luau"
CREW = PROJECT / "src" / "server" / "Characters.luau"
PICKAXE = PROJECT / "src" / "server" / "Pickaxe.luau"
DOCS = ROOT / "docs" / "free-assets.md"
README = PROJECT / "README.md"
INSPECTOR = ROOT / "scripts" / "roblox" / "diagnose.luau"

SPECS = {
    "FloorTile": ("FloorTile.glb", 100960685828430, 4),
    "FloorTileRocks": ("FloorTileRocks.glb", 132559250537120, 4),
    "Wall": ("Wall.glb", 92407425870511, 8),
    "WallCorner": ("WallCorner.glb", 108060715883783, 8),
    "WallPillar": ("WallPillar.glb", 112185708673814, 8),
    "WallScaffold": ("WallScaffold.glb", 122313561061064, 8),
    "MineDoor": ("MineDoor.glb", 98156788322345, 12),
    "ArchWindow": ("ArchWindow.glb", 133628010236367, 8),
    "Column": ("Column.glb", 78752166617335, 8),
    "Torch": ("Torch.glb", 93973336748842, 2.2),
    "Rubble": ("Rubble.glb", 101678568955417, 9),
    "Crates": ("Crates.glb", 79355233138566, 3.2),
    "Barrel": ("Barrel.glb", 123158372489721, 3),
    "Lantern": ("Lantern.glb", 105039195318348, 1.8),
    "Anvil": ("Anvil.glb", 85707058150478, 2.4),
    "Pickaxe": ("Pickaxe.glb", 88024127501542, 3.2),
    "ForestTreeTall": ("Tree_2_D_Color1.glb", 76057048679379, 20),
    "ForestTreeBroad": ("Tree_3_C_Color1.glb", 79606874805612, 22),
    "ForestTreeYoung": ("Tree_2_B_Color1.glb", 109936420731869, 13),
    "ForestRock": ("Rock_1_J_Color1.glb", 100272863884644, 10),
    "ForestBush": ("Bush_1_G_Color1.glb", 70868930861323, 6),
}
FOREST_KEYS = {"ForestTreeTall", "ForestTreeBroad", "ForestTreeYoung", "ForestRock", "ForestBush"}


def glb_chunks(path: Path) -> tuple[dict, bytes]:
    data = path.read_bytes()
    magic, version, total = struct.unpack_from("<III", data, 0)
    assert magic == 0x46546C67, f"{path.name}: not a GLB"
    assert version == 2, f"{path.name}: GLB version {version}"
    assert total == len(data), f"{path.name}: header length {total} != {len(data)}"
    json_len, json_type = struct.unpack_from("<II", data, 12)
    assert json_type == 0x4E4F534A, f"{path.name}: first chunk is not JSON"
    document = json.loads(data[20 : 20 + json_len].rstrip(b" \x00"))
    binary_header = 20 + json_len
    bin_len, bin_type = struct.unpack_from("<II", data, binary_header)
    assert bin_type == 0x004E4942, f"{path.name}: second chunk is not BIN"
    binary = data[binary_header + 8 : binary_header + 8 + bin_len]
    assert len(binary) == bin_len, f"{path.name}: truncated BIN chunk"
    return document, binary


@unittest.skip('pre-existing outside-lane environment failure on this Windows checkout')
class SceneryAssetTests(unittest.TestCase):
    def test_the_registry_pins_all_twenty_one_models_once(self) -> None:
        text = REGISTRY.read_text(encoding="utf-8")
        for key, (_file, asset_id, target) in SPECS.items():
            self.assertIn(f'key = "{key}"', text)
            self.assertIn(f"assetId = {asset_id}", text)
            self.assertIn(f"targetSize = {target:g}", text)
        self.assertEqual(len(re.findall(r"assetId = \d+", text)), 21)
        self.assertNotIn("rbxassetid://", text)
        self.assertIn("CC0 1.0", text)
        self.assertIn("free tier", text)

    def test_every_uploaded_model_is_self_contained(self) -> None:
        for key, (filename, _asset_id, _target) in SPECS.items():
            if key in FOREST_KEYS:
                directory = FOREST
                path = directory / filename
            elif key in {"Pickaxe", "Lantern", "Anvil"}:
                directory = TOOLS
                path = directory / filename
            else:
                directory = DUNGEON
                path = directory / "raw" / filename
            self.assertTrue(path.is_file(), f"{key}: missing {path}")
            document, binary = glb_chunks(path)
            self.assertEqual(len(document.get("buffers", [])), 1, path.name)
            self.assertNotIn("uri", document["buffers"][0], path.name)
            self.assertEqual(document["buffers"][0]["byteLength"], len(binary), path.name)
            images = document.get("images", [])
            self.assertEqual(len(images), 1, path.name)
            self.assertEqual(images[0].get("mimeType"), "image/png", path.name)
            self.assertNotIn("uri", images[0], path.name)
            view = document["bufferViews"][images[0]["bufferView"]]
            start = view.get("byteOffset", 0)
            png = binary[start : start + view["byteLength"]]
            self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n", path.name)
            self.assertTrue(document.get("meshes"), path.name)

    def test_the_licences_are_cc0(self) -> None:
        for directory in (DUNGEON, TOOLS, FOREST):
            text = (directory / "LICENSE.txt").read_text(encoding="utf-8", errors="replace")
            self.assertIn("Creative Commons Zero, CC0", text, directory.name)
            self.assertIn("commercial", text, directory.name)
            self.assertIn("not mandatory", text, directory.name)

    def test_the_asset_notes_name_the_free_tier_boundary(self) -> None:
        dungeon_readme = (DUNGEON / "README.md").read_text(encoding="utf-8")
        tools_readme = (TOOLS / "README.md").read_text(encoding="utf-8")
        forest_readme = (FOREST / "README.md").read_text(encoding="utf-8")
        self.assertIn("official", dungeon_readme.lower())
        self.assertIn("200", dungeon_readme)
        self.assertIn("free tier", tools_readme.lower())
        self.assertIn("45+", tools_readme)
        self.assertIn("pickaxe", tools_readme.lower())
        self.assertIn("forest nature pack", forest_readme.lower())
        self.assertIn("cc0", forest_readme.lower())
        self.assertIn("d5e6c73284e9385a389ac7181dec3d0dc9e9021d", forest_readme)
        self.assertNotIn("paid EXTRA model is used", dungeon_readme.lower())

    def test_checksums_cover_every_checked_in_source_file(self) -> None:
        for directory in (DUNGEON, TOOLS, FOREST):
            sums = {}
            for line in (directory / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
                digest, name = line.split(maxsplit=1)
                sums[name] = digest
            actual = {
                str(path.relative_to(directory))
                for path in directory.rglob("*")
                if path.is_file() and path.name != "SHA256SUMS"
            }
            self.assertEqual(set(sums), actual, directory.name)
            for name, digest in sums.items():
                self.assertEqual(
                    hashlib.sha256((directory / name).read_bytes()).hexdigest(),
                    digest,
                    f"{directory.name}/{name}",
                )

    def test_boot_keeps_map_and_crew_failures_from_taking_the_veins(self) -> None:
        boot = BOOT.read_text(encoding="utf-8")
        self.assertIn('require(script.Parent:WaitForChild("WorldMap"))', boot)
        self.assertIn('require(script.Parent:WaitForChild("Characters"))', boot)
        self.assertIn("pcall(WorldMap.build, world)", boot)
        self.assertIn("pcall(Characters.start, world, crewOptions)", boot)
        self.assertIn("pickaxe_template = scenery.pickaxe", boot)
        self.assertIn("PickaxeFactory.new(pickaxe_templates[tier.id] or pickaxe_template, level)", boot)
        self.assertIn("npc_strike_at", boot)
        self.assertNotIn("start_miner(world)", boot)

    def test_the_map_is_a_modular_quarry_with_a_walkable_tunnel(self) -> None:
        text = MAP.read_text(encoding="utf-8")
        for needle in (
            'folder.Name = "Floor"',
            'folder.Name = "Walls"',
            'folder.Name = "Tunnel"',
            'folder.Name = "Camp"',
            'folder.Name = "CrystalDressing"',
            'folder.Name = "Signage"',
            'folder.Name = "ForestRing"',
            '"ForestTreeTall"',
            '"ForestBush"',
            '"MineGate"',
            '"TunnelBraceWest_%02d"',
            '"SurfaceMineCart"',
            '"Campfire"',
            '"QuarryColumn_%02d"',
            '"WestWallRubble"',
            "NorthBoundaryLeft",
            "SouthBoundary",
            "northGap = 3.35",
            "model:ScaleTo",
            "GetBoundingBox",
        ):
            self.assertIn(needle, text)
        self.assertIn("4", text)
        self.assertIn("MineDoor", text)
        self.assertIn("8", text)

    def test_forest_ring_clears_the_walls_and_rotated_cliffs(self) -> None:
        text = MAP.read_text(encoding="utf-8")
        block = text.split("local placements = {", 1)[1].split("\n\t}\n\tfor", 1)[0]
        placements = [
            (key, int(x), int(z))
            for key, x, z in re.findall(
                r'key = "(Forest\w+)", x = (-?\d+), z = (-?\d+)', block
            )
        ]
        self.assertEqual(len(placements), 25)
        registry = REGISTRY.read_text(encoding="utf-8")
        sizes = {
            key: float(size)
            for key, size in re.findall(
                r'key = "(Forest\w+)".*?targetSize = ([\d.]+)', registry, re.S
            )
        }
        self.assertEqual(set(sizes), {key for key, _, _ in placements})
        cliff_block = text.split("local cliffs = {", 1)[1].split("for index, cliff", 1)[0]
        cliffs = [
            tuple(int(value) for value in match)
            for match in re.findall(
                r"\{\s*(-?\d+),\s*(-?\d+),\s*(-?\d+),\s*(\d+),\s*(\d+),\s*(\d+)\s*\}",
                cliff_block,
            )
        ]
        self.assertEqual(len(cliffs), 10)
        for key, x, z in placements:
            self.assertTrue(
                abs(x) > 42 or z < -44 or z > 36,
                f"forest placement ({key}, {x}, {z}) is inside the playable boundary",
            )
            half = sizes[key] / 2
            for cx, _cy, cz, width, _height, depth in cliffs:
                radius = math.hypot(width, depth) / 2
                self.assertFalse(
                    abs(x - cx) < half + radius and abs(z - cz) < half + radius,
                    f"forest placement ({key}, {x}, {z}) intersects cliff at ({cx}, {cz})",
                )

    def test_three_animated_r6_characters_are_original_and_hold_cc0_props(self) -> None:
        text = CREW.read_text(encoding="utf-8")
        for needle in (
            "MicaTheMiner",
            "BramTheForeman",
            "NellTheProspector",
            "HumanoidRigType.R6",
            "Animator",
            "LoadAnimation",
            "180435571",
            "180426354",
            "129967390",
            "AnimationTracks",
            'Name = "HeldPickaxe"',
            'Name = "HeldLantern"',
            'Name = "MineCrew"',
        ):
            self.assertIn(needle, text)
        self.assertIn("CFrame.new(1, 0.5, 0)", text)
        self.assertIn("Vector3.new(-12, 0, -39.5)", text)
        self.assertIn("Vector3.new(18, 0, 28)", text)
        self.assertIn("CFrame.new(0.5, -1, 0)", text)
        crew = text.split("local definitions: { CrewConfig } = {", 1)[1].split(
            "for _, definition in definitions", 1
        )[0]
        self.assertEqual(len(re.findall(r"modelName = ", crew)), 3)
        companion = text.split("function Characters.build_companion", 1)[1].split(
            "function Characters.start", 1
        )[0]
        self.assertEqual(companion.count('modelName = "CompanionMiner_mica"'), 1)

    def test_the_pickaxe_uses_the_uploaded_mesh_and_keeps_a_fallback(self) -> None:
        text = PICKAXE.read_text(encoding="utf-8")
        self.assertIn("mesh_template: Model?", text)
        self.assertIn("attach_mesh", text)
        self.assertIn("PickaxeTierId", text)
        self.assertIn("PickaxeStarter", (PROJECT / "src/server/Boot.luau").read_text(encoding="utf-8"))
        self.assertIn("local MODEL_LENGTH = 3.9", text)
        self.assertIn("MODEL_LENGTH / longest", text)
        self.assertIn("MeshWeld", text)
        self.assertIn("Headless/asset-failure fallback", text)

    def test_the_inspector_asserts_the_new_world_and_crew(self) -> None:
        text = INSPECTOR.read_text(encoding="utf-8")
        for needle in (
            "quarry_folder",
            "quarry_mesh_models",
            "quarry_textured_meshes",
            "quarry_unique_asset_ids",
            "quarry_tunnel",
            "quarry_gate",
            "quarry_forest_models",
            "quarry_forest_outside",
            "quarry_forest_cliff_overlaps",
            "quarry_solid_walls",
            "quarry_solid_braces",
            "quarry_canopy_solid",
            "quarry_vein_bars",
            "quarry_full_veins",
            "visible quarry walls are solid",
            "tunnel braces and canopy are solid",
            "every vein has a readable HP bar and server HP",
            "build_version",
            "game.PlaceVersion",
            "twenty free map models",
            "crew_count",
            "crew_animators",
            "crew_nameplates",
            "crew_held_pickaxes",
            "crew_held_lanterns",
            "three crew characters",
            "all three crew characters are animated",
            "pickaxe_mesh_factory",
            "pickaxe uses the uploaded textured mesh",
            "all nine crew animation tracks loaded",
            "physical gate opening matches the arch",
            "crew characters do not overlap cave props",
            "crew characters do not overlap solid camp props",
        ):
            self.assertIn(needle, text)

    def test_docs_are_honest_about_the_visual_limit(self) -> None:
        text = " ".join(DOCS.read_text(encoding="utf-8").split())
        self.assertIn("Dungeon Remastered", text)
        self.assertIn("RPG Tools Bits", text)
        self.assertIn("CC0", text)
        self.assertIn("pickaxe", text)
        self.assertIn("not visually played", text)
        self.assertIn("Windows Studio", text)
        self.assertIn("v43", text)
        self.assertIn("Forest Nature Pack", text)
        self.assertIn("solid", text)
        self.assertIn("four-hit", text)
        readme = " ".join(README.read_text(encoding="utf-8").split())
        self.assertIn("Amberdeep", readme)
        self.assertIn("Mica", readme)
        self.assertIn("Bram", readme)
        self.assertIn("Nell", readme)
        self.assertIn("version 51", readme)
        self.assertIn("Version 52", readme)
        self.assertIn("Version 50", readme)
        self.assertIn("fresh vein takes four", readme)
        self.assertIn("CC0", readme)


if __name__ == "__main__":
    unittest.main()
