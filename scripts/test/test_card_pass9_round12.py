"""Pass 9 round 12: uploaded picture ids are cleaned at load so bad assets stay 0 and are not counted."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round12(unittest.TestCase):
    def test_art_ids_load_normalized(self) -> None:
        body = src()
        clean = (
            '\t\t\tlocal n = tonumber(asset) or 0\n'
            '\t\t\tif n ~= n or n == math.huge or n == -math.huge or n <= 0 or math.floor(n) ~= n then\n'
            '\t\t\t\tn = 0\n'
            '\t\t\tend\n'
            '\t\t\tCardArt.ART[id] = n\n'
            '\t\t\tif n ~= 0 then\n'
            '\t\t\t\tfilled += 1\n'
            '\t\t\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("local ok, IDS = pcall(function()"), body.index(clean))
        self.assertLess(body.index(clean), body.index("print(string.format(\"[CardArt] %d of 43 cards have a painted picture\", filled))"))
        self.assertNotIn("CardArt.ART[id] = tonumber(asset) or 0", body)
        self.assertEqual(body.count("local n = tonumber(asset) or 0"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
