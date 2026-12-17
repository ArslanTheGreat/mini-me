"""Pass 4 round 18: a nil, NaN or non-string/non-number art id never indexes CardArt.ART."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round18(unittest.TestCase):
    def test_art_id_nan_guard(self) -> None:
        body = src()
        art = body[body.index("function CardArt.artId(g)"):body.index("function CardArt.usesArt(g)")]
        self.assertIn("\tlocal id = g.id", art)
        self.assertIn("\tif id == nil then", art)
        self.assertIn("\tif type(id) == \"number\" and (id ~= id or id == math.huge or id == -math.huge) then", art)
        self.assertIn("\tif type(id) ~= \"string\" and type(id) ~= \"number\" then", art)
        self.assertIn("\treturn cleanArtId(CardArt.ART[g.id])", art)
        self.assertLess(art.index("\tlocal id = g.id"), art.index("\treturn cleanArtId(CardArt.ART[g.id])"))
        self.assertLess(art.index("\tif id == nil then"), art.index("\treturn cleanArtId(CardArt.ART[g.id])"))
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
