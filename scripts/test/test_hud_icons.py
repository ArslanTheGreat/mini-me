"""Guard: the HUD shows each currency as an icon, not a word.

The restored v650 HudClient draws each currency chip as a TextLabel with a glyph icon
(◆, ✦, ●, +, C) and a compact number. Pass 82: the second chip is EXP, not old Glimmer. The currency word stays on the label Name, never in a
Text assignment. The currency atlas manifest remains checked as an asset, although the v650
client no longer draws its rects.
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
WORDS = ("SHARDS", "EXP", "LUMEN", "CLAIM")


class HudCurrencyIcons(unittest.TestCase):
    def setUp(self) -> None:
        self.text = HUD.read_text(encoding="utf-8")

    def test_one_glyph_chip_per_currency(self) -> None:
        self.assertIn('local label=Instance.new("TextLabel")', self.text, "the chip must build a TextLabel")
        for name, glyph in (("Shards", "◆"), ("EXP", "✦"), ("Lumen", "●"),
                            ("ClaimTrickle", "+"), ("BETA_Cores", "C")):
            self.assertIn('{"%s","%s"' % (name, glyph), self.text, "%s needs its glyph chip" % name)
        self.assertIn('t.Text = chip.icon.." "..compact(read(t.Name,0))', self.text,
                      "the chip shows its glyph and compact number")

    def test_no_currency_word_in_a_text_assignment(self) -> None:
        for line in self.text.splitlines():
            if re.search(r"\.Text\s*=", line):
                for word in WORDS:
                    self.assertNotIn(word, line, f"currency word in a Text assignment: {line.strip()}")

    def test_currency_word_is_kept_as_the_label_name(self) -> None:
        self.assertIn("label.Name=entry[1]", self.text)
        self.assertIn("byName[t.Name] = chip", self.text)

    def test_client_glyph_chips_replace_the_atlas_rects(self) -> None:
        for glyph in ("◆", "✦", "●"):
            self.assertIn(glyph, self.text)
        self.assertNotIn("ICON_RECT", self.text, "the v650 HUD uses glyph chips, not the old atlas rects")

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


if __name__ == "__main__":
    unittest.main()
