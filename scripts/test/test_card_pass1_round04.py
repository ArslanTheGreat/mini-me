"""Pass 1 round 4: bold stone frame on the wider card - 2 px rim, 1 px inner hairline, one shape.

Matches the Pokemon / Yu-Gi-Oh! continuous border: the frame is the same rounded shape for every
card, and rarity changes a strip or a symbol, never the outline. No gold, no purple frame.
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


def colour(name: str) -> tuple[int, int, int]:
    found = re.search(r"local %s = Color3\.fromRGB\((\d+), (\d+), (\d+)\)" % name, src())
    if not found:
        raise AssertionError("local %s colour is missing" % name)
    return tuple(int(v) for v in found.groups())


class CardPass1Round04(unittest.TestCase):
    def test_frame_colours_are_neutral_stone_and_rim_is_2_px(self) -> None:
        for name in ("FRAME", "FRAME_RIM", "FRAME_INK", "TITLE_BAR_INK"):
            r, g, b = colour(name)
            self.assertLessEqual(max(r, g, b) - min(r, g, b), 24, "%s must stay neutral stone" % name)
        self.assertIn("CardArt.FRAME_W = 2", src())

    def test_the_rim_and_inner_hairline_are_drawn(self) -> None:
        body = src()
        self.assertIn("root.BackgroundColor3 = FRAME", body)
        self.assertIn('rim.Name = "Rim"', body)
        self.assertIn("rim.Color = FRAME_RIM", body)
        self.assertIn("rim.Thickness = CardArt.FRAME_W", body)
        self.assertIn("rim.ApplyStrokeMode = Enum.ApplyStrokeMode.Border", body)
        self.assertIn('local inner = frame(root, "Frame", UDim2.fromOffset(CardArt.FRAME_W, CardArt.FRAME_W),', body)
        self.assertIn("UDim2.fromOffset(CardArt.W - CardArt.FRAME_W * 2, CardArt.H - CardArt.FRAME_W * 2)", body)
        self.assertIn('innerLine.Name = "Frame line"', body)
        self.assertIn("innerLine.Color = FRAME_INK", body)
        self.assertIn("innerLine.Thickness = 1", body)

    def test_one_frame_shape_and_no_banned_finish(self) -> None:
        body = src()
        self.assertEqual(body.count("corner.CornerRadius = UDim.new(0, CardArt.RADIUS)"), 2,
                         "one rounded corner on the card and one on the page")
        lowered = body.lower()
        for banned in ("rainbow", "halo", "glow", "f0c060", "fromrgb(240, 192, 96)"):
            self.assertNotIn(banned, lowered, "the card bible bans %s" % banned)
        self.assertNotIn("rank.frame", body)
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
