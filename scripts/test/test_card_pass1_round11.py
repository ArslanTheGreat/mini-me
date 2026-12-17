"""Pass 1 round 11: one static 1 px rarity shine line on the rarity strip.

Like a Quiet Ultra/Secret Rare cue: one thin line in the rank colour at 35% transparency, built
once with no tween, no loop and no rotation. No gold, no purple frame, no rainbow, no halo, no
animated effect; every card still has one rounded frame shape.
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


class CardPass1Round11(unittest.TestCase):
    def test_shine_is_one_pixel_on_the_rarity_strip_top(self) -> None:
        shine = rect("SHINE")
        bar = rect("RARITY_BAR")
        self.assertEqual(shine, {"x": 6, "y": 91, "w": 84, "h": 1})
        self.assertEqual(shine["y"], bar["y"])
        self.assertEqual(shine["x"], bar["x"])
        self.assertEqual(shine["w"], bar["w"])

    def test_shine_is_static_and_rank_coloured(self) -> None:
        body = src()
        self.assertIn('local shine = frame(root, "Rarity shine", UDim2.fromOffset(CardArt.SHINE.x, CardArt.SHINE.y),',
                      body)
        self.assertIn("UDim2.fromOffset(CardArt.SHINE.w, CardArt.SHINE.h), rank.colour)", body)
        self.assertIn("shine.BackgroundTransparency = 0.35", body)
        self.assertIn("shine.ZIndex = 4", body)
        self.assertNotIn("TweenService", body, "the shine is static")
        self.assertNotIn("shine.Rotation", body, "the shine is a plain line")
        self.assertEqual(body.count('"Rarity shine"'), 1)
        strip = body.index('local rarityStrip = frame(root, "Rarity strip"')
        shine = body.index('local shine = frame(root, "Rarity shine"')
        band = body.index('local band = frame(root, "Band"')
        self.assertLess(strip, shine)
        self.assertLess(shine, band)

    def test_banned_finishes_and_extra_frame_shapes_are_absent(self) -> None:
        body = src()
        lowered = body.lower()
        for banned in ("rainbow", "halo", "glow", "f0c060", "fromrgb(240, 192, 96)", "fromrgb(232, 226, 214)"):
            self.assertNotIn(banned, lowered, "banned finish: %s" % banned)
        self.assertEqual(body.count("corner.CornerRadius = UDim.new(0, CardArt.RADIUS)"), 2,
                         "one rounded shape on the card and one on the page")
        self.assertEqual(body.count("RankFrame"), 0, "rarity never changes the frame shape")
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
