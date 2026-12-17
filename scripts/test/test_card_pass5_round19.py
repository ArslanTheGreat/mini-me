"""Pass 5 round 19: the reveal card clamps its full width to the camera so it fits short and narrow phones."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass5Round19(unittest.TestCase):
    def test_reveal_card_viewport_clamp(self) -> None:
        body = src()
        pinned = "\t\tlocal growWidth = CINEMA_START_W + (CINEMA_FULL_W - CINEMA_START_W) * grow"
        size = "\t\tcinemaCard.Size = UDim2.new(0, growWidth, 0, growWidth * CardArt.H / CardArt.W)"
        clean = (
            "\t\tlocal cam = workspace.CurrentCamera\n"
            "\t\tlocal viewW = (cam and cam.ViewportSize.X) or 320\n"
            "\t\tlocal viewH = (cam and cam.ViewportSize.Y) or 480\n"
            "\t\tif viewW ~= viewW or viewW < 1 then viewW = 320 end\n"
            "\t\tif viewH ~= viewH or viewH < 1 then viewH = 480 end\n"
            "\t\tlocal maxWidth = math.min(CINEMA_FULL_W, math.max(CINEMA_START_W, viewW - 40), math.max(CINEMA_START_W, (viewH - 150) * CardArt.W / CardArt.H))\n"
            "\t\tgrowWidth = math.min(growWidth, maxWidth)"
        )
        self.assertIn(pinned, body)
        self.assertIn(size, body)
        self.assertIn(pinned + "\n" + clean + "\n" + size, body)
        self.assertLess(body.index(pinned), body.index("local maxWidth ="))
        self.assertLess(body.index("local maxWidth ="), body.index(size))
        self.assertEqual(body.count("local maxWidth ="), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
