"""Pass 9 round 18: a blank or non-string zone name on the not-met veil falls back to a question mark."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round18(unittest.TestCase):
    def test_not_met_zone_fallback(self) -> None:
        body = src()
        clean = (
            '\tif not string.find(zoneName, "%S") then\n'
            '\t\tzoneName = "?"\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('zoneName = string.gsub(zoneName, "%c+", " ")'), body.index(clean))
        self.assertLess(body.index(clean), body.index('line(veil, "Where"'))
        self.assertEqual(body.count('string.find(zoneName, "%S")'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
