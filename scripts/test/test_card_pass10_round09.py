"""Pass 10 round 9: the card face name cannot stay blank for whitespace string ids."""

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


class CardPass10Round09(unittest.TestCase):
    def test_face_visible_fallback(self) -> None:
        body = src(ART)
        clean = (
            '\tif type(g.name) == "string" and string.match(displayName, "%S") == nil then\n'
            '\t\tdisplayName = "?"\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('\t\tdisplayName = tostring(g.id)\n\tend'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local zoneName = type(g.zoneName) == "string" and g.zoneName or ""'))
        self.assertEqual(body.count('string.match(displayName, "%S") == nil'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
