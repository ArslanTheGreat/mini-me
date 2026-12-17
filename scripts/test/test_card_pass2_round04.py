"""Pass 2 round 4: 1 px inset hairline inside the art window gives a double card-art border."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


def rect(name: str) -> dict[str, float]:
    m = re.search(r"^CardArt\.%s = \{ ([^}]+) \}$" % name, src(), re.M)
    if not m:
        raise AssertionError("CardArt.%s is missing" % name)
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", m.group(1))}


class CardPass2Round04(unittest.TestCase):
    def test_art_inset_border_sits_inside_art(self) -> None:
        inset = rect("ART_INSET")
        art = rect("PICTURE")
        self.assertEqual(inset, {"x": 2, "y": 2, "w": 80, "h": 46})
        self.assertGreater(inset["x"], 0)
        self.assertGreater(inset["y"], 0)
        self.assertEqual(inset["x"] + inset["w"], art["w"] - 2)
        self.assertEqual(inset["y"] + inset["h"], art["h"] - 2)
        body = src()
        self.assertIn('local artInset = frame(art, "Art inset", UDim2.fromOffset(CardArt.ART_INSET.x, CardArt.ART_INSET.y),',
                      body)
        self.assertIn("UDim2.fromOffset(CardArt.ART_INSET.w, CardArt.ART_INSET.h), FRAME_INK)", body)
        self.assertIn("artInset.BackgroundTransparency = 1", body)
        self.assertIn("artInset.ZIndex = 3", body)
        self.assertIn('artInsetLine.Name = "Art inset line"', body)
        self.assertIn("artInsetLine.Color = FRAME_RIM", body)
        self.assertIn("artInsetLine.Thickness = 1", body)
        self.assertIn("artInsetLine.Parent = artInset", body)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
