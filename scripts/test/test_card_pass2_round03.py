"""Pass 2 round 3: 1 px frame foot line under the text box closes the card frame."""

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


class CardPass2Round03(unittest.TestCase):
    def test_frame_foot_sits_under_text_box_inside_pad(self) -> None:
        foot = rect("FRAME_FOOT")
        box = rect("TEXT_BOX")
        self.assertEqual(foot, {"x": 6, "y": 135, "w": 84, "h": 1})
        self.assertGreaterEqual(foot["y"], box["y"] + box["h"])
        self.assertLessEqual(foot["y"] + foot["h"], 140 - 2, "stays inside the inner frame")
        self.assertEqual(foot["x"], box["x"])
        self.assertEqual(foot["w"], box["w"])
        body = src()
        self.assertIn('local frameFoot = frame(root, "Frame foot", UDim2.fromOffset(CardArt.FRAME_FOOT.x, CardArt.FRAME_FOOT.y),',
                      body)
        self.assertIn("UDim2.fromOffset(CardArt.FRAME_FOOT.w, CardArt.FRAME_FOOT.h), FRAME_INK)", body)
        self.assertIn("frameFoot.ZIndex = 2", body)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
