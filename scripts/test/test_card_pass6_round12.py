"""Pass 6 round 12: the reveal chip clamps its width to the camera on narrow phones."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass6Round12(unittest.TestCase):
    def test_reveal_chip_width_clamp(self) -> None:
        body = src()
        block = body[body.index("local function announceCard(girlId)"):body.index("local cinemaToken = 0")]
        clean = (
            "\tlocal chipViewW = (workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize.X) or 320\n"
            "\tif chipViewW ~= chipViewW or chipViewW < 1 then\n"
            "\t\tchipViewW = 320\n"
            "\tend\n"
            "\tlocal chipW = math.max(140, math.min(220, chipViewW - 28))\n"
        )
        self.assertIn(clean, block)
        # 0b30f7d8 round 16: narrow phones use a 34 px chip height.
        self.assertIn("revealChip.Size = UDim2.fromOffset(chipW, if chipViewW < 390 then 34 else 42)", block)
        self.assertLess(block.index('revealChip.Text = "New card: '), block.index(clean))
        self.assertLess(block.index(clean), block.index("revealChip.Visible = not cinema.Visible"))
        self.assertIn("revealChip.Size = UDim2.fromOffset(220, 42)", body)
        self.assertEqual(block.count("local chipW ="), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
