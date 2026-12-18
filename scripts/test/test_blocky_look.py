"""Blocky kid look: public catalog classic Shirt and Pants on the stock R6 body.

Checks the config table, the two reference PNGs, the apply path, the fallback when a catalog ID
fails to load, and the written doc. Source and asset checks only; no Studio or Play read exists in
this workspace.
"""

from __future__ import annotations

import re
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SRC = BETA / "src"
BODY = SRC / "server" / "BlockyBody.luau"
LOOK_CONFIG = SRC / "shared" / "BlockyLook.luau"
GEN = BETA / "scripts" / "make_blocky_look.py"
ASSETS = BETA / "assets" / "look"
DOC = BETA / "docs" / "BLOCKY-LOOK.md"
SHIRT = ASSETS / "shirt-blocky-kid.png"
PANTS = ASSETS / "pants-blocky-kid.png"

# Brightness pass 2 (18 Dec 2026): pass 1 blanked both slots (0) because the old pair had white
# cuffs, a white tee and white shoes. Pass 2 wore ROBLOX Jacket (shirt) and Black Jeans (pants).
# Brightness pass 3 (18 Dec 2026): the Black Jeans shoes read light tan at noon, so the pants
# slot is blank again (0) and the stock R6 legs and feet keep their plain dark colour.
SHIRT_ID = 607785314
PANTS_ID = 0
SHIRT_NAME = "ROBLOX Jacket"
PANTS_NAME = "Black Jeans"

TEMPLATE_W, TEMPLATE_H = 585, 559
MASTER_W, MASTER_H = 1024, 512

# Official classic clothing template rectangles in the 585x559 canvas.
TORSO_FRONT = (231, 74, 128, 128)
TORSO_BACK = (427, 74, 128, 128)
RIGHT_FRONT = (217, 355, 64, 128)
LEFT_FRONT = (308, 355, 64, 128)
RIGHT_CAP_DOWN = (217, 485, 64, 64)
LEFT_CAP_DOWN = (308, 485, 64, 64)


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_comments(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def read_png(path: Path) -> tuple[int, int, list[bytearray]]:
    """Read an 8-bit RGBA PNG with the standard library only."""
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise AssertionError("%s is not a PNG" % path)
    pos = 8
    idat = bytearray()
    width = height = depth = color_type = None
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        tag = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + length]
        pos += 12 + length
        if tag == b"IHDR":
            width, height, depth, color_type, _, _, _ = struct.unpack(">IIBBBBB", body)
        elif tag == b"IDAT":
            idat.extend(body)
        elif tag == b"IEND":
            break
    if depth != 8 or color_type != 6:
        raise AssertionError("%s must be 8-bit RGBA, got depth %s type %s" % (path, depth, color_type))
    assert width is not None and height is not None
    raw = zlib.decompress(bytes(idat))
    stride = width * 4
    rows: list[bytearray] = []
    prev = bytearray(stride)
    cursor = 0
    for _ in range(height):
        filter_type = raw[cursor]
        cursor += 1
        line = bytearray(raw[cursor:cursor + stride])
        cursor += stride
        if filter_type == 1:
            for i in range(4, stride):
                line[i] = (line[i] + line[i - 4]) & 255
        elif filter_type == 2:
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 255
        elif filter_type == 3:
            for i in range(stride):
                left = line[i - 4] if i >= 4 else 0
                line[i] = (line[i] + ((left + prev[i]) >> 1)) & 255
        elif filter_type == 4:
            for i in range(stride):
                left = line[i - 4] if i >= 4 else 0
                above = prev[i]
                upper_left = prev[i - 4] if i >= 4 else 0
                p = left + above - upper_left
                pa = abs(p - left)
                pb = abs(p - above)
                pc = abs(p - upper_left)
                predictor = left if pa <= pb and pa <= pc else (above if pb <= pc else upper_left)
                line[i] = (line[i] + predictor) & 255
        elif filter_type != 0:
            raise AssertionError("unexpected PNG filter %d" % filter_type)
        rows.append(line)
        prev = line
    return width, height, rows


def pixel(rows: list[bytearray], x: int, y: int) -> tuple[int, int, int, int]:
    start = x * 4
    return tuple(rows[y][start:start + 4])


def panel_point(rect: tuple[int, int, int, int], width: int, height: int,
                fx: float, fy: float) -> tuple[int, int]:
    x, y, w, h = rect
    px = round((x + w * fx) * width / TEMPLATE_W)
    py = round((y + h * fy) * height / TEMPLATE_H)
    return min(width - 1, max(0, px)), min(height - 1, max(0, py))


class BlockyLookTest(unittest.TestCase):
    def setUp(self) -> None:
        self.config = text(LOOK_CONFIG)
        self.body = text(BODY)
        self.code = strip_comments(self.body)

    def test_config_has_the_two_catalog_ids_in_one_table(self) -> None:
        self.assertRegex(self.config, r"shirtAssetId\s*=\s*%d\b" % SHIRT_ID)
        self.assertRegex(self.config, r"pantsAssetId\s*=\s*%d\b" % PANTS_ID)
        # brightness pass 1: no white-textured catalog clothes on the R6 body
        self.assertNotRegex(self.config, r"shirtAssetId\s*=\s*122826810369690\b")
        self.assertNotRegex(self.config, r"pantsAssetId\s*=\s*8844410314\b")
        self.assertNotRegex(self.config, r"pantsAssetId\s*=\s*382537569\b",
                            "brightness pass 3: the light-shoe Black Jeans pants are out")
        self.assertIn('shirtFile = "assets/look/shirt-blocky-kid.png"', self.config)
        self.assertIn('pantsFile = "assets/look/pants-blocky-kid.png"', self.config)
        self.assertNotIn("shirtUploadFile", self.config)
        self.assertNotIn("pantsUploadFile", self.config)
        for name in ("shirtFile", "pantsFile"):
            found = re.search(r'%s\s*=\s*"([^"]+)"' % name, self.config)
            self.assertIsNotNone(found, name)
            assert found is not None
            self.assertTrue((BETA / found.group(1)).is_file(), found.group(1))
        self.assertEqual(1, self.config.count("return BlockyLook"), "one config table")
        self.assertNotIn("BlockyLook", text(SRC / "shared" / "Config.luau"),
                         "Config is read-only for us; the IDs live in Shared/BlockyLook.luau")

    def test_reference_textures_use_the_template_layout_and_colours(self) -> None:
        for path in (SHIRT, PANTS):
            with self.subTest(path=path.name):
                width, height, rows = read_png(path)
                self.assertEqual((MASTER_W, MASTER_H), (width, height), "%s size" % path.name)
                self.assertEqual(0, pixel(rows, 0, 0)[3],
                                 "%s unused template space should be transparent" % path.name)
        width, height, rows = read_png(SHIRT)
        x, y = panel_point(TORSO_FRONT, width, height, 0.5, 0.30)
        r, g, b, a = pixel(rows, x, y)
        self.assertEqual(255, a)
        self.assertGreater(g, r + 20, "teal shirt at the chest: %s" % ((r, g, b),))
        self.assertGreater(b, r + 20, "teal shirt at the chest: %s" % ((r, g, b),))
        self.assertGreater(g, 80, "teal shirt at the chest: %s" % ((r, g, b),))
        x, y = panel_point(TORSO_FRONT, width, height, 0.10, 0.90)
        r, g, b, _ = pixel(rows, x, y)
        self.assertLess(max(r, g, b), 60, "near-black jacket: %s" % ((r, g, b),))
        x, y = panel_point(TORSO_BACK, width, height, 0.25, 0.50)
        r, g, b, _ = pixel(rows, x, y)
        self.assertLess(max(r, g, b), 60, "near-black jacket back: %s" % ((r, g, b),))
        for rect in (RIGHT_FRONT, LEFT_FRONT):
            x, y = panel_point(rect, width, height, 0.5, 0.90)
            r, g, b, _ = pixel(rows, x, y)
            self.assertGreater(min(r, g, b), 180, "white cuff: %s" % ((r, g, b),))
        for rect in (RIGHT_CAP_DOWN, LEFT_CAP_DOWN):
            x, y = panel_point(rect, width, height, 0.5, 0.5)
            r, g, b, _ = pixel(rows, x, y)
            self.assertGreater(min(r, g, b), 180, "white hand end: %s" % ((r, g, b),))
        width, height, rows = read_png(PANTS)
        x, y = panel_point(TORSO_FRONT, width, height, 0.30, 0.50)
        r, g, b, a = pixel(rows, x, y)
        self.assertEqual(255, a)
        self.assertGreater(b, r + 15, "dark denim trousers: %s" % ((r, g, b),))
        self.assertGreater(b, g + 10, "dark denim trousers: %s" % ((r, g, b),))
        self.assertLess(max(r, g, b), 130, "dark denim trousers: %s" % ((r, g, b),))
        for rect in (RIGHT_FRONT, LEFT_FRONT):
            x, y = panel_point(rect, width, height, 0.5, 0.30)
            r, g, b, _ = pixel(rows, x, y)
            self.assertGreater(b, r + 15, "denim leg: %s" % ((r, g, b),))
            self.assertLess(max(r, g, b), 130, "dark denim leg: %s" % ((r, g, b),))
            x, y = panel_point(rect, width, height, 0.5, 0.90)
            r, g, b, _ = pixel(rows, x, y)
            self.assertGreater(min(r, g, b), 180, "light shoe: %s" % ((r, g, b),))
        for rect in (RIGHT_CAP_DOWN, LEFT_CAP_DOWN):
            x, y = panel_point(rect, width, height, 0.5, 0.5)
            r, g, b, _ = pixel(rows, x, y)
            self.assertGreater(min(r, g, b), 140, "light sole: %s" % ((r, g, b),))

    def test_generator_is_reference_only_and_reproduces_the_files(self) -> None:
        source = text(GEN)
        self.assertIn("def render_shirt", source)
        self.assertIn("def render_pants", source)
        self.assertIn("TEMPLATE_W, TEMPLATE_H = 585, 559", source)
        self.assertIn("MASTER_W, MASTER_H = 1024, 512", source)
        self.assertNotIn("from PIL", source, "the generator should need only the standard library")
        self.assertNotIn("-upload", source, "the drawn sheets are reference only; nothing is uploaded")
        with tempfile.TemporaryDirectory() as hold:
            result = subprocess.run([sys.executable, str(GEN), "--out", hold],
                                    capture_output=True, text=True)
            self.assertEqual(0, result.returncode, result.stderr)
            for path in (SHIRT, PANTS):
                regenerated = Path(hold) / path.name
                self.assertTrue(regenerated.is_file(), path.name)
                self.assertEqual(path.read_bytes(), regenerated.read_bytes(),
                                 "%s is not what the generator draws" % path.name)
            self.assertEqual(sorted(p.name for p in Path(hold).iterdir()),
                             ["pants-blocky-kid.png", "shirt-blocky-kid.png"])

    def test_apply_path_uses_the_catalog_ids_on_every_spawn(self) -> None:
        self.assertIn('require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("BlockyLook"))',
                      self.code)
        self.assertIn("local SHIRT_ASSET_TYPE = 11", self.code)
        self.assertIn("local PANTS_ASSET_TYPE = 12", self.code)
        self.assertIn("MarketplaceService:GetProductInfo(assetId, Enum.InfoType.Asset)", self.code)
        self.assertIn("local function stockDescription()", self.code)
        self.assertIn("local function withBlockyLook(desc)", self.code)
        self.assertIn("local shirtId = BlockyLook.shirtAssetId", self.code)
        self.assertIn("local pantsId = BlockyLook.pantsAssetId", self.code)
        self.assertIn("desc.Shirt = shirtId", self.code)
        self.assertIn("desc.Pants = pantsId", self.code)
        self.assertIn("desc.GraphicTShirt = 0", self.code)
        self.assertIn("humanoid:ApplyDescription(desc)", self.code)
        # The player's own avatar description, accessories and scale are never read or applied.
        for forbidden_avatar in ("GetHumanoidDescriptionFromUserIdAsync", "GetHumanoidDescriptionFromUserId",
                                 "GetAppliedDescription", "player.UserId", "applyOwnLook"):
            self.assertNotIn(forbidden_avatar, self.code,
                             "BlockyBody must not copy the player avatar: " + forbidden_avatar)
        for forbidden in ("desc.Head =", "desc.HeadColor", "desc.TorsoColor", "desc.LeftArmColor",
                          "desc.RightArmColor", "desc.LeftLegColor", "desc.RightLegColor",
                          "SetAccessories", "Accessories", 'Instance.new("Accessory")',
                          'Instance.new("Part")', "Weld", "Motor6D", "Humanoid.HipHeight =",
                          "Enum.HumanoidRigType.R15", ".Size =", ".Color ="):
            self.assertNotIn(forbidden, self.code, "BlockyBody must keep the player rig: " + forbidden)
        # Hooked for every spawn and respawn, plus any player already in the server.
        self.assertIn("player.CharacterAdded:Connect(function(character)", self.code)
        self.assertIn("BlockyBody.dress(character)", self.code)
        self.assertIn("BlockyBody.dress(player.Character)", self.code)
        self.assertIn("StarterPlayer.LoadCharacterAppearance = false", self.code)

    def test_missing_asset_leaves_the_slot_blank_and_keeps_stock_r6(self) -> None:
        start = self.code.index("local function withBlockyLook(desc)")
        end = self.code.index("\nend", start)
        helper = self.code[start:end]
        shirt_guard = helper.index("classicAssetOk(shirtId, SHIRT_ASSET_TYPE)")
        shirt_write = helper.index("desc.Shirt = shirtId")
        pants_guard = helper.index("classicAssetOk(pantsId, PANTS_ASSET_TYPE)")
        pants_write = helper.index("desc.Pants = pantsId")
        self.assertLess(shirt_guard, shirt_write, "Shirt must be written only when its ID loads")
        self.assertLess(pants_guard, pants_write, "Pants must be written only when its ID loads")
        self.assertEqual(1, self.code.count("desc.Shirt ="), "only the guarded Shirt write exists")
        self.assertEqual(1, self.code.count("desc.Pants ="), "only the guarded Pants write exists")
        self.assertIn("return desc", helper)
        self.assertNotRegex(helper, r"desc\.(Shirt|Pants)\s*=\s*0\b",
                            "a failed ID leaves the blank clean description slot")
        self.assertNotIn("else", helper, "no else branch may restore the player's own clothing")
        # A failed slot never puts the player's own clothes back on the rig.
        self.assertNotIn("GetHumanoidDescriptionFromUserId", self.code)
        self.assertNotIn("GetAppliedDescription", self.code)
        # The asset check refuses a missing, deleted or wrong-type asset.
        check_start = self.code.index("local function classicAssetOk(assetId, assetType)")
        check_end = self.code.index("\nend", check_start)
        check = self.code[check_start:check_end]
        self.assertIn('type(assetId) ~= "number" or assetId <= 0', check)
        self.assertIn("pcall(function()", check)
        self.assertIn("tonumber(info.AssetTypeId) == assetType", check)
        self.assertIn("return false", check)
        # A failed ApplyDescription rebuilds stock R6 from the same clean description.
        self.assertIn("local function swapBody(character, player, desc)", self.code)
        self.assertIn("result = swapBody(character, player, desc)", self.code)
        self.assertIn("local function r6ModelFrom(desc)", self.code)
        self.assertIn("return Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)",
                      self.code)
        self.assertLess(self.code.index("local desc = descriptionFor(player, humanoid)"),
                        self.code.index("humanoid:ApplyDescription(desc)"),
                        "the clean description is applied to the R6 body")

    def test_doc_names_the_assets_ids_process_and_fallback(self) -> None:
        self.assertTrue(DOC.is_file(), "docs/BLOCKY-LOOK.md is missing")
        doc = text(DOC)
        for phrase in (SHIRT_NAME, PANTS_NAME, str(SHIRT_ID), str(PANTS_ID),
                       "Classic **Shirt**", "Classic **Pants**", "AssetTypeId 11",
                       "AssetTypeId 12", "IsForSale", "public catalog", "HumanoidDescription",
                       "R6", "shirtAssetId", "pantsAssetId", "shirt-blocky-kid.png",
                       "pants-blocky-kid.png", "Nothing to upload", "flat", "layered"):
            self.assertIn(phrase, doc, "BLOCKY-LOOK.md is missing %r" % phrase)
        self.assertIn("fallback", doc.lower())
        self.assertIn("GetProductInfo", doc)
        self.assertIn("player's own", doc)


if __name__ == "__main__":
    unittest.main()
