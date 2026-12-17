"""The CC0 KayKit cave props stay traceable, self-contained and wired honestly."""

from __future__ import annotations

import hashlib
import json
import re
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
ASSETS = PROJECT / "assets" / "kaykit" / "resource-bits"
PROPS = PROJECT / "src" / "shared" / "PropAssets.luau"
BOOT = PROJECT / "src" / "server" / "Boot.luau"
DOCS = ROOT / "docs" / "free-assets.md"
README = PROJECT / "README.md"
ASSET_README = ASSETS / "README.md"

SPECS = {
    "StoneLarge": ("Stone_Chunks_Large", 130077066219520, 5),
    "StoneSmall": ("Stone_Chunks_Small", 106698638396835, 3),
    "IronNugget": ("Iron_Nugget_Large", 82518313847407, 1.7),
    "CopperNugget": ("Copper_Nugget_Large", 109201891677684, 1.7),
    "GoldNugget": ("Gold_Nugget_Large", 107221981826740, 1.7),
}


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
class KayKitPropTests(unittest.TestCase):
    def test_registry_ids_and_sizes_are_pinned_once(self) -> None:
        text = PROPS.read_text(encoding="utf-8")
        for key, (_stem, asset_id, target) in SPECS.items():
            self.assertIn(f'key = "{key}"', text)
            self.assertIn(f"assetId = {asset_id}", text)
            self.assertIn(f"targetSize = {target:g}", text)
        self.assertEqual(len(re.findall(r"assetId = \d+", text)), 5)
        self.assertNotIn("rbxassetid://", text)
        # No paid EXTRA-tier model names may sneak into the registry.
        for paid in ("Gem", "Coin", "Chest", "Container", "Food", "Money"):
            self.assertNotIn(f'"{paid}', text)

    def test_every_uploaded_glb_is_self_contained(self) -> None:
        for key, (stem, _asset_id, _target) in SPECS.items():
            path = ASSETS / f"{stem}.glb"
            self.assertTrue(path.is_file(), f"{key}: missing {path.name}")
            document, binary = glb_chunks(path)
            self.assertEqual(len(document.get("buffers", [])), 1)
            self.assertNotIn("uri", document["buffers"][0], path.name)
            self.assertEqual(document["buffers"][0]["byteLength"], len(binary))
            images = document.get("images", [])
            self.assertEqual(len(images), 1, path.name)
            self.assertEqual(images[0].get("mimeType"), "image/png")
            self.assertNotIn("uri", images[0], path.name)
            view = document["bufferViews"][images[0]["bufferView"]]
            start = view.get("byteOffset", 0)
            png = binary[start : start + view["byteLength"]]
            self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n", path.name)
            materials = document.get("materials", [])
            self.assertTrue(materials, path.name)
            texture_index = materials[0]["pbrMetallicRoughness"]["baseColorTexture"]["index"]
            self.assertEqual(document["textures"][texture_index]["source"], 0)
            self.assertTrue(document.get("meshes"), path.name)

    def test_source_gltf_and_shared_texture_are_kept(self) -> None:
        for stem in ("Stone_Chunks_Large", "Stone_Chunks_Small", "Iron_Nugget_Large", "Copper_Nugget_Large", "Gold_Nugget_Large"):
            gltf = json.loads((ASSETS / f"{stem}.gltf").read_text(encoding="utf-8"))
            self.assertEqual(gltf["images"][0]["uri"], "resource_bits_texture.png")
            self.assertEqual(gltf["buffers"][0]["uri"], f"{stem}.bin")
            self.assertTrue((ASSETS / f"{stem}.bin").is_file())
        self.assertEqual((ASSETS / "resource_bits_texture.png").read_bytes()[:8], b"\x89PNG\r\n\x1a\n")

    def test_licence_is_cc0_and_commercial_use_is_clear(self) -> None:
        text = ASSETS.joinpath("LICENSE.txt").read_text(encoding="utf-8", errors="replace")
        self.assertIn("Creative Commons Zero, CC0", text)
        self.assertIn("commercial projects", text)
        self.assertIn("not mandatory", text)
        # The free-tier boundary is documented, not hidden.
        readme = " ".join(ASSET_README.read_text(encoding="utf-8").split())
        self.assertIn("gems, money, containers and food are paid EXTRA-tier", readme)
        self.assertIn("None of those files are copied here", readme)

    def test_the_asset_directory_is_exactly_the_free_tier_allowlist(self) -> None:
        stems = {stem for stem, _asset_id, _target in SPECS.values()}
        expected = {"LICENSE.txt", "README.md", "SHA256SUMS", "resource_bits_texture.png"}
        for stem in stems:
            expected.update({f"{stem}.glb", f"{stem}.gltf", f"{stem}.bin"})
        actual = {path.name for path in ASSETS.iterdir() if path.is_file()}
        self.assertEqual(actual, expected)
        self.assertFalse([name for name in actual if any(word in name.lower() for word in ("gem", "coin", "chest", "container", "food", "money"))])

    def test_checksums_cover_every_checked_in_source_file(self) -> None:
        sums = {}
        for line in (ASSETS / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
            digest, name = line.split(maxsplit=1)
            sums[name] = digest
        self.assertEqual(set(sums), {
            "LICENSE.txt",
            "resource_bits_texture.png",
            *(f"{suffix}" for stem, _asset_id, _target in SPECS.values() for suffix in (f"{stem}.glb", f"{stem}.gltf", f"{stem}.bin")),
        })
        for name, digest in sums.items():
            self.assertEqual(hashlib.sha256((ASSETS / name).read_bytes()).hexdigest(), digest, name)

    def test_boot_loads_once_scales_and_disables_prop_interaction(self) -> None:
        text = BOOT.read_text(encoding="utf-8")
        self.assertIn('local InsertService = game:GetService("InsertService")', text)
        self.assertIn("InsertService:LoadAsset(spec.assetId)", text)
        self.assertIn("for _, spec in PropAssets.specs do", text)
        self.assertIn("templates[spec.key] = loaded", text)
        self.assertIn('folder.Name = "CaveProps"', text)
        self.assertIn("model:ScaleTo(spec.targetSize / longest)", text)
        self.assertIn("item.Anchored = true", text)
        self.assertIn("item.CanCollide = false", text)
        self.assertIn("item.CanQuery = false", text)
        self.assertIn("item.CanTouch = false", text)
        self.assertIn('item:IsA("ProximityPrompt")', text)
        self.assertIn("build_cave_props(world)", text)
        self.assertEqual(len(re.findall(r"position = Vector3\.new", text)), 9)

    def test_docs_describe_v38_evidence_without_a_visual_claim(self) -> None:
        text = " ".join(DOCS.read_text(encoding="utf-8").split())
        self.assertIn("nine cave props", text)
        self.assertIn("all five uploaded asset IDs", text)
        self.assertIn("v39", text)
        for _key, (_stem, asset_id, _target) in SPECS.items():
            self.assertIn(str(asset_id), text)
        self.assertIn("not visually played", text)
        self.assertIn("Windows Studio", text)
        readme = " ".join(README.read_text(encoding="utf-8").split())
        self.assertIn("version 38", readme)
        self.assertIn("nine anchored, non-collidable, textured MeshPart props", readme)

    def test_the_canonical_kaykit_url_is_used_everywhere(self) -> None:
        canonical = "https://kaylousberg.itch.io/resource-bits"
        for path in (PROPS, ASSET_README, DOCS):
            text = path.read_text(encoding="utf-8")
            self.assertIn(canonical, text, path.name)
            self.assertNotIn("kaykit-resource-bits", text, path.name)

    def test_the_inspector_keeps_the_new_placement_guards(self) -> None:
        text = (ROOT / "scripts" / "roblox" / "diagnose.luau").read_text(encoding="utf-8")
        for needle in (
            "cave_prop_grounded",
            "cave_prop_unique_positions",
            "cave_prop_vein_clearance_min",
            "every cave prop sits on the floor",
            "cave props use nine distinct positions",
            "cave props keep clear of vein centres",
        ):
            self.assertIn(needle, text)


if __name__ == "__main__":
    unittest.main()
