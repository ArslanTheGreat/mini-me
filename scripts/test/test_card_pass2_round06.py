"""Pass 2 round 6: short static rarity sheen on the strip bottom right adds foil feel without noise."""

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


class CardPass2Round06(unittest.TestCase):
    def test_rarity_sheen_is_short_static_and_inside_strip(self) -> None:
        tip = rect("SHINE_TIP")
        strip = rect("RARITY_BAR")
        self.assertEqual(tip, {"x": 70, "y": 104, "w": 20, "h": 1})
        self.assertGreaterEqual(tip["x"], strip["x"])
        self.assertLessEqual(tip["x"] + tip["w"], strip["x"] + strip["w"])
        self.assertLessEqual(tip["y"] + tip["h"], strip["y"] + strip["h"])
        body = src()
        self.assertEqual(body.count('"Rarity shine"'), 1)
        self.assertIn('local sheen = frame(root, "Rarity sheen", UDim2.fromOffset(CardArt.SHINE_TIP.x, CardArt.SHINE_TIP.y),',
                      body)
        self.assertIn("UDim2.fromOffset(CardArt.SHINE_TIP.w, CardArt.SHINE_TIP.h), rank.colour)", body)
        self.assertIn("sheen.BackgroundTransparency = 0.55", body)
        self.assertIn("sheen.ZIndex = 4", body)
        for banned in ("TweenService:", "TweenInfo.new"):
            self.assertNotIn(banned, body)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
