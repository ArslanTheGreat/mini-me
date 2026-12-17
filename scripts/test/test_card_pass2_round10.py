"""Pass 2 round 10: 1 px bottom edge closes the rarity strip between art window and text box."""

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


class CardPass2Round10(unittest.TestCase):
    def test_rarity_bottom_edge(self) -> None:
        edge = rect("RARITY_EDGE")
        strip = rect("RARITY_BAR")
        self.assertEqual(edge, {"x": 6, "y": 104, "w": 84, "h": 1})
        self.assertEqual(edge["x"], strip["x"])
        self.assertEqual(edge["w"], strip["w"])
        self.assertEqual(edge["y"] + edge["h"], strip["y"] + strip["h"])
        body = src()
        self.assertIn('local rarityEdge = frame(root, "Rarity edge", UDim2.fromOffset(CardArt.RARITY_EDGE.x, CardArt.RARITY_EDGE.y),',
                      body)
        self.assertIn("UDim2.fromOffset(CardArt.RARITY_EDGE.w, CardArt.RARITY_EDGE.h), FRAME_INK)", body)
        self.assertIn("rarityEdge.ZIndex = 2", body)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
