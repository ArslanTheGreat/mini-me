"""Pass 10 round 8: the tap page heading cannot stay blank for whitespace ids."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass10Round08(unittest.TestCase):
    def test_heading_visible_fallback(self) -> None:
        body = src(ART)
        clean = (
            '\tif string.match(heading.Text, "%S") == nil then\n'
            '\t\theading.Text = "?"\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('\t\t\theading.Text = headingFallback\n\t\tend\n\tend'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local abilityName = abilityParts(g)'))
        self.assertEqual(body.count('string.match(heading.Text, "%S") == nil'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
