"""World pass 1 round 11: VillageCavern lamps, lanterns and pocket lights are capped."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def luma(rgb: tuple[int, int, int]) -> float:
    r, g, b = rgb
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0


class VillageCavernLightsTest(unittest.TestCase):
    def test_source_lights_and_tier_values_are_capped(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            glow = [float(v) for v in re.findall(r"glowBrightness = ([0-9.]+)", src)]
            fill = [float(v) for v in re.findall(r"fillBrightness = ([0-9.]+)", src)]
            self.assertGreaterEqual(len(glow), 3, path)
            self.assertLessEqual(max(glow), 1.5, f"{path}: glow {glow}")
            self.assertLessEqual(max(fill), 0.75, f"{path}: fill {fill}")
            numeric_ranges = [float(v) for v in re.findall(r"\.Range = ([0-9.]+)\b", src)]
            self.assertTrue(numeric_ranges)
            self.assertLessEqual(max(numeric_ranges), 30.0, f"{path}: range {numeric_ranges}")
            numeric_bright = [float(v) for v in re.findall(r"\.Brightness = ([0-9.]+)\b", src)]
            self.assertLessEqual(max(numeric_bright), 1.4, f"{path}: brightness {numeric_bright}")
            self.assertIn("fill.Range = math.min(28, math.max(w, length) + 14)", src)
            fill_block = src[src.index("fill.Color = if tier.id == \"timber\""):src.index("fill.Brightness = tier.fillBrightness")]
            for r, g, b in re.findall(r"Color3\.fromRGB\((\d+), (\d+), (\d+)\)", fill_block):
                self.assertLessEqual(luma((int(r), int(g), int(b))), 0.72, f"{path}: fill colour")
            fill_host = re.search(r'part\(model, "Fill",[^\n]*Color3\.fromRGB\((\d+), (\d+), (\d+)\)', src)
            self.assertIsNotNone(fill_host)
            self.assertLessEqual(luma(tuple(int(v) for v in fill_host.groups())), 0.60)
            stone = re.search(r"local STONE = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", src)
            self.assertIsNotNone(stone)
            self.assertLessEqual(luma(tuple(int(v) for v in stone.groups())), 0.62)
            timber = re.search(r"seamColor = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", src)
            self.assertIsNotNone(timber)
            self.assertLessEqual(luma(tuple(int(v) for v in timber.groups())), 0.72)
            lantern_line = next(line for line in src.splitlines() if 'part(parent, "Lantern"' in line)
            self.assertIn("Enum.Material.Glass", lantern_line)
            lantern_rgb = re.search(r"Color3\.fromRGB\((\d+), (\d+), (\d+)\)", lantern_line)
            self.assertLessEqual(luma(tuple(int(v) for v in lantern_rgb.groups())), 0.72)
            pocket = src[src.index("function Cavern.open_pocket"):src.index("local function setSpent")]
            self.assertIn("light.Range = math.max(light.Range, 30)", pocket)
            self.assertIn("light.Brightness = math.max(light.Brightness, 1.3)", pocket)

    def test_map_copy_keeps_its_map_patches(self) -> None:
        src = read(MAP)
        self.assertIn('local Players = game:GetService("Players")', src)
        self.assertIn("landingHooked", src)
        self.assertIn("BETA village build skipped", src)


if __name__ == "__main__":
    unittest.main()
