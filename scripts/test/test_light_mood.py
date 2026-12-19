"""Light mood: the map sits in a dim, hazy look; only gems, shards and effects stay bright.

Master, 17 Dec 2026: "also need u to do less bright stuff u know like the whites really be bright
lights man go with the asth4ic maybe the gems cant be bright thats cool but not areas and shit".

Rules held here, written first and failing on the old source:
  * surface light (DayCycle) stays in a dim-hazy band: Brightness <= 1.55 (noon <= 1.45),
    ExposureCompensation <= 0.10, OutdoorAmbient <= 150, ColorShift_Top warm and <= 235,
    fog <= 140, Atmosphere density >= 0.22 and haze >= 1.4;
  * the surface air (RusticLook.AIR) and the post grade (GemGradePost) do not bloom or white out;
  * no map part above luminance 0.60 unless it is a gem, shard or effect;
  * lights capped at Brightness <= 1.6 and Range <= 40;
  * Neon only on gems, shards and effects;
  * Reflectance <= 0.05 on map parts;
  * the runtime MoodLight pass enforces the same rules on the saved place, runs at boot in BETA
    and in the HL/LM map copies, and never writes the Lighting service;
  * gems, gem cards, gem girls and shards keep their shipped look.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"

DAY = BETA / "server" / "DayCycle.luau"
LOOK = BETA / "server" / "RusticLook.luau"
PAINT = BETA / "server" / "WorldPaint.luau"
CAVERN = BETA / "server" / "VillageCavern.luau"
VAULT = BETA / "server" / "VaultDress.luau"
WELL = BETA / "server" / "DeepWell.luau"
DOORS = BETA / "server" / "TravelDoors.luau"
AREA = BETA / "server" / "AreaLight.luau"
MOTION = BETA / "client" / "WorldMotion.luau"
MINING = BETA / "server" / "PhysicalMining.luau"
RUSH = BETA / "server" / "SeamRush.luau"
TOY = BETA / "server" / "ToyPalette.luau"
MOOD = BETA / "server" / "MoodLight.luau"
MOOD_MAP = MAP / "Server" / "MoodLight.luau"

# Boofy's 13 read-only files and the shared Config: never edited by this pass.
READ_ONLY = {
    "HudLayout.luau", "HudButtons.luau", "HudClient.luau", "VillageSnipeHud.luau", "Shop.luau",
    "Outfitters.luau", "FieldBag.luau", "HudNotices.luau", "BagClient.luau", "Config.luau",
    "GuidanceHud.luau", "WalletHud.luau", "Boot.luau",
}

MAX_LUMA = 0.60
MAX_BRIGHTNESS = 1.6
MAX_RANGE = 40.0
MAX_REFLECTANCE = 0.05


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def code_only(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def luma(rgb: tuple[int, int, int]) -> float:
    return (0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]) / 255.0


def rgb_of(source: str, name: str) -> tuple[int, int, int]:
    m = re.search(r"\b%s\s*=\s*Color3\.fromRGB\((\d+),\s*(\d+),\s*(\d+)\)" % re.escape(name), source)
    if not m:
        raise AssertionError(f"{name} not found")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def day_keys(source: str) -> list[dict]:
    rows = []
    for line in source.splitlines():
        if "h =" not in line or "b =" not in line:
            continue

        def triple(key: str) -> tuple[int, int, int]:
            m = re.search(key + r" = \{ (\d+), (\d+), (\d+) \}", line)
            if not m:
                raise AssertionError(f"{key} missing in {line[:80]}")
            return int(m.group(1)), int(m.group(2)), int(m.group(3))

        rows.append({
            "h": float(re.search(r"h = ([0-9.]+)", line).group(1)),
            "b": float(re.search(r"\bb = ([0-9.]+)", line).group(1)),
            "exp": float(re.search(r"exp = ([0-9.]+)", line).group(1)),
            "amb": triple("amb"),
            "out": triple("out"),
            "top": triple("top"),
            "bot": triple("bot"),
            "atmo": triple("atmo"),
            "decay": triple("decay"),
            "fog": triple("fog"),
            "den": float(re.search(r"den = ([0-9.]+)", line).group(1)),
            "haze": float(re.search(r"haze = ([0-9.]+)", line).group(1)),
        })
    return rows


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class SurfaceBandTest(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(DAY)
        self.rows = day_keys(self.src)

    def test_every_hour_sits_in_the_dim_hazy_band(self) -> None:
        self.assertGreaterEqual(len(self.rows), 8)
        for row in self.rows:
            h = row["h"]
            self.assertGreaterEqual(row["b"], 0.85, f"hour {h}: brightness below readable")
            self.assertLessEqual(row["b"], 1.55, f"hour {h}: brightness {row['b']} is a floodlight")
            self.assertGreaterEqual(row["exp"], -0.05, f"hour {h}: exposure too dark")
            self.assertLessEqual(row["exp"], 0.10, f"hour {h}: exposure {row['exp']} overexposes")
            self.assertLessEqual(max(row["out"]), 150, f"hour {h}: outdoor ambient {row['out']} is white")
            self.assertLessEqual(max(row["amb"]), 85, f"hour {h}: ambient {row['amb']} is white")
            self.assertLessEqual(max(row["top"]), 235, f"hour {h}: ColorShift_Top {row['top']} is near white")
            r, g, b = row["top"]
            if 6.0 <= h <= 20.0:
                self.assertGreaterEqual(r, g, f"hour {h}: top shift lost its warm order")
                self.assertGreaterEqual(g, b, f"hour {h}: top shift lost its warm order")
                self.assertGreaterEqual(r - b, 25, f"hour {h}: top shift is not warm")
            self.assertLessEqual(max(row["bot"]), 110, f"hour {h}: bottom shift is too bright")
            self.assertLessEqual(max(row["fog"]), 140, f"hour {h}: fog {row['fog']} is overexposed")
            self.assertLessEqual(max(row["atmo"]), 170, f"hour {h}: atmosphere {row['atmo']} is white")
            self.assertGreaterEqual(row["den"], 0.22, f"hour {h}: haze density {row['den']} is too thin")
            self.assertGreaterEqual(row["haze"], 1.4, f"hour {h}: haze {row['haze']} is too clear")

    def test_noon_is_not_blown_out(self) -> None:
        noon = [r for r in self.rows if r["h"] == 12.0][0]
        self.assertLessEqual(noon["b"], 1.45, "noon brightness is a floodlight")
        self.assertLessEqual(noon["exp"], 0.05, "noon exposure washes the stone out")
        self.assertLessEqual(max(noon["out"]), 150)
        self.assertLessEqual(max(noon["fog"]), 140)

    def test_night_stays_readable(self) -> None:
        midnight = [r for r in self.rows if r["h"] == 0.0][0]
        self.assertGreaterEqual(midnight["b"], 0.9, "below 0.9 the village disappears")
        self.assertGreaterEqual(min(midnight["out"]), 70, "outdoor ambient must still light the paths")
        self.assertGreaterEqual(min(midnight["amb"]), 45, "ambient must not fall to black")

    def test_environment_scales_are_low(self) -> None:
        diffuse = float(re.search(r"Lighting\.EnvironmentDiffuseScale = ([0-9.]+)", self.src).group(1))
        specular = float(re.search(r"Lighting\.EnvironmentSpecularScale = ([0-9.]+)", self.src).group(1))
        self.assertLessEqual(diffuse, 0.30, "diffuse environment light is too strong")
        self.assertLessEqual(specular, 0.25, "specular environment light is too strong")
        self.assertIn("math.abs(Lighting.EnvironmentDiffuseScale - %.2f) > 0.01" % diffuse, self.src)
        self.assertIn("math.abs(Lighting.EnvironmentSpecularScale - %.2f) > 0.01" % specular, self.src)
        fog_end = float(re.search(r"Lighting\.FogEnd = (\d+)", self.src).group(1))
        self.assertGreaterEqual(fog_end, 600, "fog end too short reads as a white wall")

    def test_surface_air_is_hazy_and_not_white(self) -> None:
        src = text(LOOK)
        air = src[src.index("Look.AIR = {"):]
        air = air[: air.index("\n}")]
        colour = rgb_of(air, "colour")
        self.assertLessEqual(max(colour), 170, f"air colour {colour} is near white")
        density = float(re.search(r"density = ([0-9.]+)", air).group(1))
        haze = float(re.search(r"haze = ([0-9.]+)", air).group(1))
        glare = float(re.search(r"glare = ([0-9.]+)", air).group(1))
        self.assertGreaterEqual(density, 0.22, "air density too thin")
        self.assertGreaterEqual(haze, 1.6, "air haze too clear")
        self.assertLessEqual(glare, 0.05, "air glare is a white bloom")

    def test_post_grade_does_not_bloom_whites(self) -> None:
        src = text(CAVERN)
        block = src[src.index("local function applyPalette()"):]
        block = block[: block.index("\nend\n")]
        intensity = float(re.search(r"bloom\.Intensity = ([0-9.]+)", block).group(1))
        threshold = float(re.search(r"bloom\.Threshold = ([0-9.]+)", block).group(1))
        self.assertLessEqual(intensity, 0.20, "bloom intensity is too strong")
        self.assertGreaterEqual(threshold, 1.6, "bloom threshold lets ordinary whites glow")
        cc_brightness = float(re.search(r"cc\.Brightness = (-?[0-9.]+)", block).group(1))
        cc_contrast = float(re.search(r"cc\.Contrast = ([0-9.]+)", block).group(1))
        tint = rgb_of(block, "TintColor")
        self.assertLessEqual(cc_brightness, 0.0, "colour correction brightens the frame")
        self.assertLessEqual(cc_contrast, 0.15, "colour correction contrast is too harsh")
        self.assertLessEqual(max(tint), 240, f"colour correction tint {tint} is near white")
        density = float(re.search(r"atmo\.Density = ([0-9.]+)", block).group(1))
        haze = float(re.search(r"atmo\.Haze = ([0-9.]+)", block).group(1))
        glare = float(re.search(r"atmo\.Glare = ([0-9.]+)", block).group(1))
        atmo = rgb_of(block, "atmo.Color")
        self.assertGreaterEqual(density, 0.22, "post air density too thin")
        self.assertGreaterEqual(haze, 0.6, "post air haze too clear")
        self.assertLessEqual(glare, 0.08, "post air glare is a white bloom")
        self.assertLessEqual(max(atmo), 180, f"post air colour {atmo} is near white")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class LightCapTest(unittest.TestCase):
    """Every light the source makes sits under Brightness 1.6 and Range 40."""

    def files(self) -> list[Path]:
        out = []
        for layer in ("server", "shared", "client"):
            for path in sorted((BETA / layer).glob("*.luau")):
                if path.name in READ_ONLY:
                    continue
                out.append(path)
        return out

    def test_no_source_light_brightness_above_the_cap(self) -> None:
        bad = []
        for path in self.files():
            src = code_only(text(path))
            for m in re.finditer(r"(?<!Lighting)(?<!cc)(?<!grade)\b(?:[A-Za-z_]\w*)\.Brightness\s*=\s*([0-9.]+)", src):
                value = float(m.group(1))
                if value > MAX_BRIGHTNESS:
                    bad.append(f"{path.name}: .Brightness = {value}")
            for m in re.finditer(r"Brightness = big and ([0-9.]+) or ([0-9.]+)", src):
                for value in (float(m.group(1)), float(m.group(2))):
                    if value > MAX_BRIGHTNESS:
                        bad.append(f"{path.name}: big lantern Brightness {value}")
            for m in re.finditer(r"glowBrightness = ([0-9.]+)", src):
                if float(m.group(1)) > MAX_BRIGHTNESS:
                    bad.append(f"{path.name}: glowBrightness = {m.group(1)}")
            for key in ("rimNear", "rimFar", "floorNear", "floorFar"):
                for m in re.finditer(r"\b%s = ([0-9.]+)" % key, src):
                    if float(m.group(1)) > MAX_BRIGHTNESS:
                        bad.append(f"{path.name}: {key} = {m.group(1)}")
            for m in re.finditer(r"Rings\.LIGHT_BRIGHTNESS = ([0-9.]+)", src):
                if float(m.group(1)) > MAX_BRIGHTNESS:
                    bad.append(f"{path.name}: Rings.LIGHT_BRIGHTNESS = {m.group(1)}")
            for m in re.finditer(r"TweenService:Create\([^)]*,\s*TweenInfo\.new\([^)]*\),\s*\{\s*Brightness = ([0-9.]+)", src):
                if float(m.group(1)) > MAX_BRIGHTNESS:
                    bad.append(f"{path.name}: tween Brightness = {m.group(1)}")
            for m in re.finditer(r"bumpLight\(\w+, ([0-9.]+)\)", src):
                if float(m.group(1)) > 0.5:
                    bad.append(f"{path.name}: pulse adds {m.group(1)}")
            for m in re.finditer(r"forgeLight\.Brightness = if d < 220 then ([0-9.]+) \+ math\.sin\([^)]*\) \* ([0-9.]+) \+ math\.sin\([^)]*\) \* ([0-9.]+)", src):
                peak = float(m.group(1)) + float(m.group(2)) + float(m.group(3))
                if peak > MAX_BRIGHTNESS:
                    bad.append(f"{path.name}: forge peak {peak:.2f}")
            for m in re.finditer(r"(?:spot|point)\(\s*\"[^\"]+\",\s*Vector3\.new\([^)]*\),\s*([0-9.]+),\s*([0-9.]+)", src):
                if float(m.group(1)) > MAX_BRIGHTNESS:
                    bad.append(f"{path.name}: rig light Brightness {m.group(1)}")
        self.assertEqual([], bad, "lights above the cap: " + "; ".join(bad))

    def test_no_source_light_range_above_the_cap(self) -> None:
        bad = []
        for path in self.files():
            src = code_only(text(path))
            for line in src.splitlines():
                if not re.search(r"\bRange\s*=\s*", line):
                    continue
                if not re.search(r"light|Light|\.Range|blink|TweenService|Range = math\.", line):
                    continue
                m = re.search(r"\bRange\s*=\s*([0-9.]+)", line)
                if m and float(m.group(1)) > MAX_RANGE:
                    bad.append(f"{path.name}: {line.strip()[:90]}")
            for m in re.finditer(r"(?:spot|point)\(\s*\"[^\"]+\",\s*Vector3\.new\([^)]*\),\s*[0-9.]+,\s*([0-9.]+)", src):
                if float(m.group(1)) > MAX_RANGE:
                    bad.append(f"{path.name}: rig light Range {m.group(1)}")
        self.assertEqual([], bad, "lights above the range cap: " + "; ".join(bad))

    def test_the_tier_fill_range_is_capped(self) -> None:
        src = text(CAVERN)
        m = re.search(r"fill\.Range = ([^\n]+)", src)
        self.assertIsNotNone(m)
        assert m is not None
        self.assertIn("math.min(36", m.group(1), "the tier fill range must be capped, not 74 to 94 studs")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPaletteTest(unittest.TestCase):
    def test_rustic_look_palette_is_muted(self) -> None:
        src = text(LOOK)
        block = src[src.index("local P = {"):]
        block = block[: block.index("\n}")]
        for name in ("plaster", "glass", "flame", "brass", "stoneWarm", "stoneGrey", "timberMid",
                     "timberDark", "rust", "copper", "moss", "shadow"):
            colour = rgb_of(block, name)
            self.assertLessEqual(luma(colour), MAX_LUMA, f"RusticLook.{name} {colour} luma {luma(colour):.2f}")

    def test_world_paint_palette_is_muted(self) -> None:
        src = text(PAINT)
        block = src[src.index("local P = {"):]
        block = block[: block.index("\n}")]
        for name in ("plaster", "glass", "flame", "brass", "stoneWarm", "stoneGrey", "timberMid",
                     "timberDark", "rust", "copper", "moss", "mossDeep", "mossPale", "water", "shadow", "shadowSoft"):
            colour = rgb_of(block, name)
            self.assertLessEqual(luma(colour), MAX_LUMA, f"WorldPaint.{name} {colour} luma {luma(colour):.2f}")
        self.assertIn('d:FindFirstAncestor("Tier_vault")', src, "WorldPaint must leave the vault tier to VaultSurfaces or VillageCavern")

    def test_toy_palette_is_muted(self) -> None:
        src = text(TOY)
        block = src[src.index("local P = {"):]
        block = block[: block.index("\n}")]
        for name in ("mint", "mintDeep", "coral", "coralDeep", "butter", "butterDeep", "sky", "cream",
                     "creamDeep", "honey", "honeyDeep", "slate", "slateDeep", "leaf", "leafDeep", "sea", "seaDeep"):
            colour = rgb_of(block, name)
            self.assertLessEqual(luma(colour), MAX_LUMA, f"ToyPalette.{name} {colour} luma {luma(colour):.2f}")

    def test_village_cavern_map_colors_are_muted(self) -> None:
        src = text(CAVERN)
        for name in ("STONE", "PLANK", "WOOD", "IRON", "DARK"):
            colour = rgb_of(src, name)
            self.assertLessEqual(luma(colour), MAX_LUMA, f"VillageCavern.{name} {colour} luma {luma(colour):.2f}")
        for pattern, label in (
            (r'part\(model, "Arena floor".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Arena floor"),
            (r'part\(model, "Arena inset".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Arena inset"),
            (r'part\(model, "Arena rim".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Arena rim"),
            (r'local crest = part\(mouth, "Crest".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Crest"),
            (r'part\(model, "Brazier bowl".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Brazier bowl"),
            (r'local mouthLamp = part\(mouthModel, "Mouth lamp".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Mouth lamp"),
            (r'local lamp = part\(shaft, "Shaft lantern".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Shaft lantern"),
            (r'local bulb = part\(parent, "Lantern".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Lantern bulb"),
        ):
            m = re.search(pattern, src)
            self.assertIsNotNone(m, label)
            assert m is not None
            colour = tuple(int(x) for x in m.groups())
            self.assertLessEqual(luma(colour), MAX_LUMA, f"VillageCavern {label} {colour} luma {luma(colour):.2f}")
        # the seam cut face is a map part: it must not lerp toward white
        self.assertNotIn("tier.seamColor:Lerp(Color3.fromRGB(255, 255, 255)", src,
                         "the seam cut face still lerps toward white")
        m = re.search(r"local pale = tier\.seamColor:Lerp\(Color3\.fromRGB\((\d+), (\d+), (\d+)\), ([0-9.]+)\)", src)
        self.assertIsNotNone(m, "the seam cut face formula is missing")
        assert m is not None
        target = tuple(int(m.group(i)) for i in (1, 2, 3))
        self.assertLessEqual(luma(target), 0.40, "the seam cut face target is not dark")
        # the invisible fill host is not a white part
        m = re.search(r'part\(model, "Fill".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', src)
        self.assertIsNotNone(m)
        assert m is not None
        self.assertLessEqual(luma(tuple(int(x) for x in m.groups())), MAX_LUMA, "the fill host is white")
        # the arena rim and the beacon cap are glass, not glowing slabs
        self.assertIn('"Arena rim", Vector3.new(24, 0.66, 0.5)', src)
        rim = src[src.index('"Arena rim", Vector3.new(24, 0.66, 0.5)'):]
        rim = rim[: rim.index("\n")]
        self.assertIn("Enum.Material.Glass", rim, "the arena rim is still Neon")
        cap = src[src.index('name .. " cap"'):]
        cap = cap[: cap.index("\n")]
        self.assertIn("Enum.Material.Glass", cap, "the beacon cap is still a Neon slab")

    def test_vault_dress_and_deep_well_colors_are_muted(self) -> None:
        vault = text(VAULT)
        block = vault[vault.index("local C = {"):]
        block = block[: block.index("\n}")]
        for name in ("timber", "timberDark", "beam", "stone", "stonePale", "moss", "mossDeep", "sack",
                     "iron", "rust", "dust"):
            colour = rgb_of(block, name)
            self.assertLessEqual(luma(colour), MAX_LUMA, f"VaultDress.{name} {colour} luma {luma(colour):.2f}")
        well = text(WELL)
        for name in ("stone", "deep"):
            colour = rgb_of(well, name)
            self.assertLessEqual(luma(colour), MAX_LUMA, f"DeepWell.{name} {colour} luma {luma(colour):.2f}")
        for pattern, label in (
            (r'part\(model, "Portal step".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Portal step"),
            (r'part\(model, "Rune".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Rune"),
            (r'part\(model, "Portal beam".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Portal beam"),
        ):
            m = re.search(pattern, well, re.S)
            self.assertIsNotNone(m, label)
            assert m is not None
            colour = tuple(int(x) for x in m.groups())
            self.assertLessEqual(luma(colour), MAX_LUMA, f"DeepWell {label} {colour} luma {luma(colour):.2f}")

    def test_world_motion_water_is_not_white(self) -> None:
        src = text(MOTION)
        for pattern, label in (
            (r'part\(wash, "Wash".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Wash"),
            (r'part\(wash, "WashLine".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "WashLine"),
            (r'part\(foam, "FoamBand".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "FoamBand"),
            (r'part\(splash, "SplashRing".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "SplashRing"),
        ):
            m = re.search(pattern, src)
            self.assertIsNotNone(m, label)
            assert m is not None
            colour = tuple(int(x) for x in m.groups())
            self.assertLessEqual(luma(colour), MAX_LUMA, f"WorldMotion {label} {colour} luma {luma(colour):.2f}")

    def test_seam_rush_and_mining_flash_are_muted(self) -> None:
        rush = text(RUSH)
        for pattern, label in (
            (r'part\(m, "Gold crack".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Gold crack"),
            (r'part\(m, "Rush glow".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Rush glow"),
            (r'part\(holder, "Rush beam".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Rush beam"),
            (r'part\(holder, "Rush cap".*?Color3\.fromRGB\((\d+), (\d+), (\d+)\)', "Rush cap"),
        ):
            m = re.search(pattern, rush, re.S)
            self.assertIsNotNone(m, label)
            assert m is not None
            colour = tuple(int(x) for x in m.groups())
            self.assertLessEqual(luma(colour), MAX_LUMA, f"SeamRush {label} {colour} luma {luma(colour):.2f}")
        cap = rush[rush.index('"Rush cap"'):]
        cap = cap[: cap.index(")", cap.index("Enum.Material.")) + 1]
        self.assertIn("Enum.Material.Glass", cap, "the rush cap is still a Neon slab")
        mining = text(MINING)
        m = re.search(r"core\.Color = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", mining)
        self.assertIsNotNone(m, "the cut face colour is missing")
        assert m is not None
        colour = tuple(int(x) for x in m.groups())
        self.assertLessEqual(luma(colour), MAX_LUMA, f"PhysicalMining cut face {colour} luma {luma(colour):.2f}")

    def test_travel_doors_bright_lerp_is_small(self) -> None:
        src = text(DOORS)
        m = re.search(r"local bright = colour:Lerp\(Color3\.fromRGB\(255, 255, 255\), ([0-9.]+)\)", src)
        self.assertIsNotNone(m)
        assert m is not None
        self.assertLessEqual(float(m.group(1)), 0.15, "the rift blades lerp too far toward white")
        m = re.search(r"rift\.Transparency = ([0-9.]+)", src)
        self.assertIsNotNone(m)
        assert m is not None
        self.assertGreaterEqual(float(m.group(1)), 0.45, "the rift is too solid and bright")

    def test_lantern_panes_are_glass_not_neon(self) -> None:
        src = text(LOOK)
        pane = src[src.index('local pane = part("Lantern pane"'):]
        pane = pane[: pane.index("\n")]
        self.assertIn("M.Glass", pane, "the lantern pane is still Neon")
        hanging = src[src.index('local pane = part("Hanging lantern"'):]
        hanging = hanging[: hanging.index("\n")]
        self.assertIn("M.Glass", hanging, "the hanging lantern is still Neon")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MoodLightModuleTest(unittest.TestCase):
    def setUp(self) -> None:
        self.assertTrue(MOOD.is_file(), "MoodLight.luau is missing from BETA server")
        self.src = text(MOOD)

    def test_module_exists_in_beta_and_map_copy(self) -> None:
        self.assertTrue(MOOD_MAP.is_file(), "MoodLight.luau is missing from the HL/LM map copy")
        self.assertEqual(text(MOOD_MAP), self.src, "the map copy must match BETA")

    def test_constants_hold_the_rules(self) -> None:
        self.assertIn("MoodLight.MAX_LUMA = 0.60", self.src)
        self.assertIn("MoodLight.MAX_BRIGHTNESS = 1.6", self.src)
        self.assertIn("MoodLight.MAX_RANGE = 40", self.src)
        self.assertIn("MoodLight.MAX_REFLECTANCE = 0.05", self.src)

    def test_allowlist_covers_gems_shards_and_effects(self) -> None:
        for word in ("gem", "crystal", "shard", "core", "crack glow", "brazier fire", "candle flame",
                     "washline", "foamband", "splashring", "rift", "blade", "spill", "portal beam",
                     "portal face", "rush beam", "rush glow", "mist", "smoke", "sparkle"):
            self.assertIn(f'"{word}"', self.src, f"allowlist missing {word}")

    def test_skip_list_covers_girls_and_characters(self) -> None:
        for word in ("DeepWellGirls", "GirlCards", "Humanoid"):
            self.assertIn(word, self.src, f"skip list missing {word}")

    def test_it_never_writes_the_lighting_service(self) -> None:
        self.assertIsNone(re.search(r"\bLighting\.\w+\s*=", code_only(self.src)),
                          "MoodLight must not write the Lighting service")

    def test_it_never_moves_or_deletes_a_part(self) -> None:
        src = code_only(self.src)
        for bad in (":Destroy()", ".CFrame =", ".Size =", ".Position =", ".Parent ="):
            self.assertNotIn(bad, src, f"MoodLight must not change geometry: {bad}")

    def test_it_is_idempotent_and_has_an_off_switch(self) -> None:
        self.assertIn('MoodLight.ATTRIBUTE = "HG_MoodLight"', self.src)
        self.assertIn('MoodLight.OFF_ATTRIBUTE = "HG_MoodOff"', self.src)
        self.assertIn("if workspace:GetAttribute(MoodLight.ATTRIBUTE) then", self.src)
        self.assertIn("if workspace:GetAttribute(MoodLight.OFF_ATTRIBUTE) then", self.src)
        self.assertIn("return", self.src)

    def test_it_is_called_at_boot_in_beta_and_in_the_map_copy(self) -> None:
        beta = text(CAVERN)
        self.assertIn('require(script.Parent:WaitForChild("MoodLight"))', beta)
        self.assertIn("MoodLight.start()", beta)
        self.assertIn('d.Name == "Cut face"', beta,
                      "the seam break face guard must keep the cut faces matte stone")
        self.assertLess(beta.index("RusticLook.start()"), beta.index("MoodLight.start()"),
                        "MoodLight must run after the look pass")
        map_cavern = text(MAP / "Server" / "VillageCavern.luau")
        self.assertIn('ipairs({ "Guidance", "TravelDoors", "MoodLight" })', map_cavern,
                      "the map branch must start MoodLight")
        self.assertIn("mod.start()", map_cavern)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapCopyParityTest(unittest.TestCase):
    def test_changed_files_match_their_map_copies(self) -> None:
        for layer, name in (
            ("server", "DayCycle.luau"), ("server", "RusticLook.luau"), ("server", "WorldPaint.luau"),
            ("server", "MoodLight.luau"), ("server", "PhysicalMining.luau"), ("server", "SeamRush.luau"),
            ("server", "GreatTreeRoute.luau"), ("server", "TownDresser.luau"), ("server", "MineLife.luau"),
            ("server", "Claim.luau"), ("server", "CreatureSkin.luau"), ("server", "FindTruth.luau"),
            ("server", "Hoverboard.luau"), ("server", "RusticFinish.luau"), ("server", "RusticForms.luau"),
            ("server", "RusticShapes.luau"), ("server", "ToyPalette.luau"),
            ("client", "WorldMotion.luau"), ("client", "ToolInput.luau"), ("client", "RadiantRing.luau"),
            ("client", "VerdantRoots.luau"),
        ):
            beta = BETA / layer / name
            copy = MAP / ("Server" if layer == "server" else "Client") / name
            self.assertTrue(copy.is_file(), f"missing map copy {name}")
            self.assertEqual(text(copy), text(beta), f"{name} differs from its map copy")

    def test_patched_village_cavern_keeps_the_new_values_in_both_copies(self) -> None:
        for path in (CAVERN, MAP / "Server" / "VillageCavern.luau"):
            src = text(path)
            for needle in ("glowBrightness = 0.9", "glowBrightness = 0.8", "glowBrightness = 1.0",
                           "seamColor = Color3.fromRGB(170, 182, 188)", "bloom.Intensity = 0.16",
                           "bloom.Threshold = 1.75", "Color3.fromRGB(142, 136, 122)",
                           "tier.seamColor:Lerp(Color3.fromRGB(72, 74, 80), 0.70)"):
                self.assertIn(needle, src, f"{path.name} missing {needle}")


if __name__ == "__main__":
    unittest.main()
