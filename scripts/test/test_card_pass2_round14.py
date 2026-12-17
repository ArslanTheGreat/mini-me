"""Pass 2 round 14: a round dark medallion plate behind the shape token makes it read like a card attribute badge."""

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


class CardPass2Round14(unittest.TestCase):
    def test_token_plate_centred_on_token(self) -> None:
        plate = rect("TOKEN_PLATE")
        token = rect("TOKEN")
        self.assertEqual(plate, {"x": 78, "y": 38, "w": 14, "h": 14})
        self.assertEqual(plate["x"] + plate["w"] / 2, token["x"] + token["w"] / 2)
        self.assertEqual(plate["y"] + plate["h"] / 2, token["y"] + token["h"] / 2)
        body = src()
        self.assertIn('local tokenPlate = frame(root, "Token plate", UDim2.fromOffset(CardArt.TOKEN_PLATE.x, CardArt.TOKEN_PLATE.y),',
                      body)
        self.assertIn("UDim2.fromOffset(CardArt.TOKEN_PLATE.w, CardArt.TOKEN_PLATE.h), TITLE_BAR_INK)", body)
        self.assertIn("tokenPlate.ZIndex = 3", body)
        self.assertIn("plateCorner.CornerRadius = UDim.new(1, 0)", body)
        self.assertIn("plateCorner.Parent = tokenPlate", body)
        self.assertIn("plateEdge.Color = FRAME_RIM", body)
        self.assertIn("plateEdge.Thickness = 1", body)
        self.assertIn("plateEdge.Parent = tokenPlate", body)
        self.assertLess(body.index("tokenPlate.ZIndex = 3"), body.index("token(root, rank.token, rank.colour)"))
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
