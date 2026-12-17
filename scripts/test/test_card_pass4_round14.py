"""Pass 4 round 14: a soft strip-colour stroke on the tap page facts line keeps rank text clear."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round14(unittest.TestCase):
    def test_page_facts_stroke(self) -> None:
        body = src()
        self.assertIn("\tfacts.ZIndex = 5\n\tfacts.TextStrokeColor3 = RARITY_BAR_INK\n\tfacts.TextStrokeTransparency = 0.5", body)
        self.assertLess(body.index("facts.TextStrokeTransparency = 0.5"), body.index('local bondTrack = frame(page, "Bond track"'))
        self.assertEqual(body.count("facts.TextStrokeColor3"), 1)
        self.assertEqual(body.count("facts.TextStrokeTransparency"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
