"""Pass 5 round 15: the party edge shows only the slots that fit the phone height."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass5Round15(unittest.TestCase):
    def test_party_edge_height_fit(self) -> None:
        body = src()
        clean = (
            '\tlocal camera = workspace.CurrentCamera\n'
            '\tlocal viewH = (camera and camera.ViewportSize.Y) or 0\n'
            '\tif viewH ~= viewH or viewH < 1 then\n'
            '\t\tviewH = 480\n'
            '\tend\n'
            '\tif math.abs(viewH) == math.huge then\n'
            '\t\tviewH = 480\n'
            '\tend\n'
            '\tlocal fitSlots = math.max(1, math.floor((viewH - 30) / (CardArt.H + 10)))\n'
            '\twhile #others > fitSlots do\n'
            '\t\ttable.remove(others)\n'
            '\tend'
        )
        self.assertIn(clean, body)
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        self.assertIn(clean, draw)
        self.assertLess(draw.index("edge.Visible = #others > 0"), draw.index("local fitSlots ="))
        self.assertLess(draw.index("while #others > fitSlots do"), draw.index("for i, girl in ipairs(others) do"))
        self.assertEqual(draw.count("local fitSlots ="), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
