"""Pass 1 round 1: the card look research must be fresh, cited and mapped to the wider card.

Master's order of 17 Dec 2026: the floating cards need to be wider and more like Yu-Gi-Oh or
Pokemon cards. Research first: frame, art window, title bar, text box, stats and rarity shine.
This guard reads docs/CARD-LOOK-RESEARCH.md only (no network, no Studio).
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / "docs" / "CARD-LOOK-RESEARCH.md"


def page() -> str:
    return RESEARCH.read_text(encoding="utf-8")


class CardPass1Round01(unittest.TestCase):
    def test_research_covers_pokemon_yugioh_and_roblox_with_sources(self) -> None:
        text = page()
        for heading in ("Pokemon TCG", "Yu-Gi-Oh", "Roblox card and inventory games"):
            self.assertIn(heading, text)
        for source in ("getzukan.com", "yugipedia.com", "tcgprotectors.com", "rip.fan",
                       "create.roblox.com", "playqub.it"):
            self.assertIn(source, text, "the research must cite %s" % source)

    def test_research_records_rarity_shine_and_our_rules(self) -> None:
        text = page().lower()
        for word in ("rarity shine", "foil", "secret rare", "ultra rare", "ultimate rare"):
            self.assertIn(word, text, "rarity finish research is missing %r" % word)
        # the bible bans gold, purple frames, rainbows and halos, so the research must say what we take instead
        for word in ("no gold", "no rainbow", "static", "subtle"):
            self.assertIn(word, text, "the research must record the card rule: %r" % word)

    def test_research_maps_to_the_wider_card_geometry(self) -> None:
        text = page()
        self.assertIn("96 x 140", text, "the new card design is 96 x 140 (0.686, like Yu-Gi-Oh!)")
        for part in ("Title bar", "Art window", "Rarity strip", "Text box", "Stats", "Description page"):
            self.assertIn(part, text, "the research mapping is missing %s" % part)
        self.assertRegex(text, r"Read date: 2026-12-17")


if __name__ == "__main__":
    unittest.main(verbosity=2)
