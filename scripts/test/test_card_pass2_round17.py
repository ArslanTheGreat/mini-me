"""Pass 2 round 17: a 2 px dark floor line at the art window bottom grounds the portrait and picture."""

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


class CardPass2Round17(unittest.TestCase):
    def test_art_floor_shadow(self) -> None:
        floor = rect("ART_FLOOR")
        art = rect("PICTURE")
        self.assertEqual(floor, {"x": 6, "y": 88, "w": 84, "h": 2})
        self.assertEqual(floor["x"], art["x"])
        self.assertEqual(floor["w"], art["w"])
        self.assertEqual(floor["y"] + floor["h"], art["y"] + art["h"])
        body = src()
        self.assertIn('local artFloor = frame(root, "Art floor", UDim2.fromOffset(CardArt.ART_FLOOR.x, CardArt.ART_FLOOR.y),',
                      body)
        self.assertIn("UDim2.fromOffset(CardArt.ART_FLOOR.w, CardArt.ART_FLOOR.h), FRAME_INK)", body)
        self.assertIn("artFloor.BackgroundTransparency = 0.35", body)
        self.assertIn("artFloor.ZIndex = 3", body)
        self.assertNotIn("TweenService", body)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
