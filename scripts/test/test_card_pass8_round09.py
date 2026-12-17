"""Pass 8 round 9: a party edge slot never concatenates a table or NaN id into its name."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass8Round09(unittest.TestCase):
    def test_edge_slot_name_safe(self) -> None:
        body = src()
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        clean = (
            '\t\tlocal slotId = tostring(girl.id)\n'
            '\t\tif type(girl.id) ~= "string" and type(girl.id) ~= "number" then\n'
            '\t\t\tslotId = "?"\n'
            '\t\tend\n'
            '\t\tif type(girl.id) == "number" and (girl.id ~= girl.id or girl.id == math.huge or girl.id == -math.huge) then\n'
            '\t\t\tslotId = "?"\n'
            '\t\tend\n'
            '\t\tslot.Name = "Slot " .. slotId'
        )
        self.assertIn(clean, draw)
        self.assertNotIn('slot.Name = "Slot " .. girl.id', draw)
        self.assertEqual(draw.count("local slotId ="), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
