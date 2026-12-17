"""Pass 1 round 7: rarity band runs the full inner height and the shape token moves into the art.

Band: 3 x 128 at 6, 6 (from y 6 to y 134, inside the 6 px pad). Token: 10 x 10 at 80, 40, in the
top right corner of the 84 x 50 art window. Rarity is still band + shape + word at once.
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


class CardPass1Round07(unittest.TestCase):
    def test_band_and_token_geometry(self) -> None:
        band = rect("BAND")
        token = rect("TOKEN")
        art = rect("PICTURE")
        self.assertEqual(band, {"x": 6, "y": 6, "w": 3, "h": 128})
        self.assertEqual(band["y"] + band["h"], 140 - 6, "band ends on the inner bottom pad")
        self.assertEqual(token, {"x": 80, "y": 40, "w": 10, "h": 10})
        self.assertGreaterEqual(token["x"], art["x"])
        self.assertLessEqual(token["x"] + token["w"], art["x"] + art["w"])
        self.assertGreaterEqual(token["y"], art["y"])
        self.assertLessEqual(token["y"] + token["h"], art["y"] + art["h"])

    def test_band_and_token_use_their_rects(self) -> None:
        body = src()
        self.assertIn('local band = frame(root, "Band", UDim2.fromOffset(CardArt.BAND.x, CardArt.BAND.y),', body)
        self.assertIn("UDim2.fromOffset(CardArt.BAND.w, CardArt.BAND.h), rank.colour)", body)
        self.assertIn('local at = frame(parent, "Token", UDim2.fromOffset(CardArt.TOKEN.x, CardArt.TOKEN.y),', body)
        self.assertIn("UDim2.fromOffset(CardArt.TOKEN.w, CardArt.TOKEN.h), colour)", body)
        self.assertIn("at.ZIndex = 4", body)
        self.assertIn('root:SetAttribute("Token", rank.token)', body)

    def test_all_rank_shapes_are_kept(self) -> None:
        body = src()
        for part in ('kind == "circle" or kind == "ring"', 'kind == "ring"', 'kind == "diamond"', 'kind == "triangle"'):
            self.assertIn(part, body, "rank shape %s must stay" % part)
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
