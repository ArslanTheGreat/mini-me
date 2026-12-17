"""Pass 8 round 10: a grid card slot never concatenates a table or NaN id into its name."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass8Round10(unittest.TestCase):
    def test_grid_slot_name_safe(self) -> None:
        body = src()
        page = body.split("function drawPageNow()", 1)[1].split("-- ---------------------------------------------------------------- the reveal cinematic", 1)[0]
        clean = (
            '\t\t\t\tlocal slotId = tostring(girl.id)\n'
            '\t\t\t\tif type(girl.id) ~= "string" and type(girl.id) ~= "number" then\n'
            '\t\t\t\t\tslotId = "?"\n'
            '\t\t\t\tend\n'
            '\t\t\t\tif type(girl.id) == "number" and (girl.id ~= girl.id or girl.id == math.huge or girl.id == -math.huge) then\n'
            '\t\t\t\t\tslotId = "?"\n'
            '\t\t\t\tend\n'
            '\t\t\t\tslot.Name = "Card slot " .. slotId'
        )
        self.assertIn(clean, page)
        self.assertNotIn('slot.Name = "Card slot " .. girl.id', page)
        self.assertEqual(page.count("local slotId ="), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
