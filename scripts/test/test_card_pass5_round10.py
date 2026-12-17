"""Pass 5 round 10: the tap page facts line cleans control characters and shows the canonical Rough fallback rarity."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass5Round10(unittest.TestCase):
    def test_page_facts_clean_and_canonical(self) -> None:
        body = src()
        pinned = '\tfacts.ZIndex = 5\n\tfacts.TextStrokeColor3 = RARITY_BAR_INK\n\tfacts.TextStrokeTransparency = 0.5'
        clean = (
            '\tlocal familyText = type(g.family) == "string" and string.gsub(g.family, "%c+", " ") or ""\n'
            '\tlocal roleText = type(g.role) == "string" and string.gsub(g.role, "%c+", " ") or ""\n'
            '\tlocal rarityLabel = RANK[rarityKey] and rarityKey or "Rough"\n'
            '\tfacts.Text = string.format("%s gem   -   %s trade   -   %s", familyText, roleText, rarityLabel)'
        )
        self.assertIn(pinned, body)
        self.assertIn(pinned + "\n" + clean, body)
        self.assertLess(body.index(pinned + "\n" + clean), body.index('local bondTrack = frame(page, "Bond track"'))
        self.assertEqual(body.count("local rarityLabel = RANK[rarityKey]"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
