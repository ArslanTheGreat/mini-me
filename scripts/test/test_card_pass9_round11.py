"""Pass 9 round 11: blank string girl ids get a visible safe slot name on the edge and grid."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass9Round11(unittest.TestCase):
    def test_blank_slot_id_names(self) -> None:
        body = src()
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        page = body.split("function drawPageNow()", 1)[1].split("-- ---------------------------------------------------------------- the reveal cinematic", 1)[0]
        edge_clean = (
            '\t\tslot.Name = "Slot " .. slotId\n'
            '\t\tif slotId == "" then\n'
            '\t\t\tslot.Name = "Slot ?"\n'
            '\t\tend'
        )
        grid_clean = (
            '\t\t\t\tslot.Name = "Card slot " .. slotId\n'
            '\t\t\t\tif slotId == "" then\n'
            '\t\t\t\t\tslot.Name = "Card slot ?"\n'
            '\t\t\t\tend'
        )
        self.assertIn(edge_clean, draw)
        self.assertIn(grid_clean, page)
        self.assertLess(draw.index(edge_clean), draw.index("-- margin from the edge"))
        self.assertLess(page.index(grid_clean), page.index("slot.LayoutOrder = i"))
        self.assertEqual(body.count('slot.Name = "Slot ?"'), 1)
        self.assertEqual(body.count('slot.Name = "Card slot ?"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
