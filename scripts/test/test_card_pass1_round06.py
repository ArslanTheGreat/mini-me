"""Pass 1 round 6: the rarity strip replaces the old footer plate, full inner width at 6, 91.

The strip sits between the art window and the text box, like the type line of a Yu-Gi-Oh! card.
The rarity word stays 12 px BuilderSans in the rank colour; the old footer plate is gone.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARDART.read_text(encoding="utf-8")


def rect(name: str) -> dict[str, float]:
    found = re.search(r"^CardArt\.%s = \{ ([^}]+) \}$" % name, src(), re.M)
    if not found:
        raise AssertionError("CardArt.%s is missing" % name)
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", found.group(1))}


class CardPass1Round06(unittest.TestCase):
    def test_rarity_bar_and_word_row_fit_between_art_and_bottom(self) -> None:
        bar = rect("RARITY_BAR")
        word = rect("RARITY")
        art = rect("PICTURE")
        self.assertEqual(bar, {"x": 6, "y": 91, "w": 84, "h": 14})
        self.assertEqual(word, {"x": 10, "y": 91, "w": 76, "h": 14})
        self.assertGreaterEqual(bar["y"], art["y"] + art["h"] + 1, "strip is under the art window")
        self.assertLessEqual(bar["x"] + bar["w"], 96 - 6)
        self.assertGreaterEqual(word["x"], bar["x"])
        self.assertLessEqual(word["x"] + word["w"], bar["x"] + bar["w"])
        self.assertLessEqual(word["y"] + word["h"], bar["y"] + bar["h"])

    def test_rarity_strip_is_opaque_and_built_in_order(self) -> None:
        body = src()
        self.assertIn('local rarityStrip = frame(root, "Rarity strip", UDim2.fromOffset(CardArt.RARITY_BAR.x, CardArt.RARITY_BAR.y),',
                      body)
        self.assertIn("RARITY_BAR_INK)", body)
        self.assertNotIn("rarityStrip.BackgroundTransparency", body)
        self.assertNotIn("CardArt.FOOTER", body, "the old footer plate is replaced")
        self.assertNotIn('"Footer"', body)
        art = body.index('local art = frame(root, "Art"')
        strip = body.index('local rarityStrip = frame(root, "Rarity strip"')
        band = body.index('local band = frame(root, "Band"')
        self.assertLess(art, strip)
        self.assertLess(strip, band)
        word = body[body.index('local wordLabel = line(root, "Rarity"'):]
        self.assertIn("Enum.Font.BuilderSans, rank.colour, word", word)
        self.assertIn("CardArt.LINE_SIZE", word)
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
