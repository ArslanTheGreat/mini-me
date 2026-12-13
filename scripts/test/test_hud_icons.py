"""Pass 108: the HUD shows each currency as an icon, not a word.

The audit found the arcade HUD's currency was a TextLabel. These tests hold the replacement in place: one
ImageLabel per currency, no currency word inside a Text assignment, and an atlas manifest with four 32x32
cells that the client's rects match.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HUD = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "HudClient.luau"
ATLAS = ROOT / "projects" / "hidden-gems-beta" / "assets" / "hud" / "currency-atlas.png"
MANIFEST = ROOT / "projects" / "hidden-gems-beta" / "assets" / "hud" / "currency-atlas.json"
WORDS = ("SHARDS", "GLIMMER", "LUMEN", "CLAIM")


class HudCurrencyIcons(unittest.TestCase):
    def setUp(self) -> None:
        self.text = HUD.read_text(encoding="utf-8")

    def test_one_image_label_per_currency(self) -> None:
        self.assertIn('Instance.new("ImageLabel")', self.text, "the chip must build an ImageLabel")
        for icon in ("gem", "shard", "lumen", "glimmer"):
            self.assertRegex(self.text, rf"{icon} = Rect\.new\(\d+, \d+, 32, 32\)", f"{icon} needs a 32x32 rect")
        self.assertEqual(self.text.count("chip(strip,"), 4, "four currency chips")

    def test_no_currency_word_in_a_text_assignment(self) -> None:
        for line in self.text.splitlines():
            if re.search(r"\.Text\s*=", line):
                for word in WORDS:
                    self.assertNotIn(word, line, f"currency word in a Text assignment: {line.strip()}")

    def test_currency_word_is_kept_as_an_attribute(self) -> None:
        self.assertIn('SetAttribute("Currency", label)', self.text)

    def test_atlas_manifest_has_four_32px_icons(self) -> None:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        icons = manifest["icons"]
        self.assertEqual(sorted(icons), ["gem", "glimmer", "lumen", "shard"])
        for name, rect in icons.items():
            self.assertEqual((rect["w"], rect["h"]), (32, 32), f"{name} must be 32x32")
        self.assertEqual((manifest["width"], manifest["height"]), (128, 32))

    def test_atlas_png_matches_the_manifest(self) -> None:
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("Pillow is not installed: pip install Pillow, or run bash scripts/setup_host.sh")

        with Image.open(ATLAS) as img:
            self.assertEqual(img.size, (128, 32))
            self.assertEqual(img.mode, "RGBA")

    def test_client_rects_match_the_manifest(self) -> None:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))["icons"]
        for name, rect in manifest.items():
            self.assertIn(f"{name} = Rect.new({rect['x']}, {rect['y']}, 32, 32)", self.text)


if __name__ == "__main__":
    unittest.main()
