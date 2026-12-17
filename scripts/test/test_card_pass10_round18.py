"""Pass 10 round 18: whitespace-only slot ids get safe edge and grid names."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass10Round18(unittest.TestCase):
    def test_slot_name_whitespace_guard(self) -> None:
        body = src(CLIENT)
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        page = body.split("function drawPageNow()", 1)[1].split("-- ---------------------------------------------------------------- the reveal cinematic", 1)[0]
        edge_clean = (
            '\t\tif slotId == "" then\n'
            '\t\t\tslot.Name = "Slot ?"\n'
            '\t\tend\n'
            '\t\tif string.match(slotId, "%S") == nil then\n'
            '\t\t\tslot.Name = "Slot" .. " ?"\n'
            '\t\tend'
        )
        grid_clean = (
            '\t\t\t\tif slotId == "" then\n'
            '\t\t\t\t\tslot.Name = "Card slot ?"\n'
            '\t\t\t\tend\n'
            '\t\t\t\tif string.match(slotId, "%S") == nil then\n'
            '\t\t\t\t\tslot.Name = "Card slot" .. " ?"\n'
            '\t\t\t\tend'
        )
        self.assertIn(edge_clean, draw)
        self.assertIn(grid_clean, page)
        self.assertLess(draw.index(edge_clean), draw.index("-- margin from the edge"))
        self.assertLess(page.index(grid_clean), page.index("slot.LayoutOrder = i"))
        self.assertEqual(body.count('slot.Name = "Slot ?"'), 1)
        self.assertEqual(body.count('slot.Name = "Card slot ?"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
