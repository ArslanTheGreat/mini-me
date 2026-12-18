"""Pass 11 round 9: Escape closes the card detail view before the collection page."""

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


class CardPass11Round09(unittest.TestCase):
    def test_escape_closes_detail_first(self) -> None:
        body = src(CLIENT)
        clean = (
            '\tif input.KeyCode == Enum.KeyCode.Escape and detail and detail.Visible then\n'
            '\t\tdetail.Visible = false\n'
            '\telseif input.KeyCode == Enum.KeyCode.Escape and page.Visible then'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('if processed or UserInputService:GetFocusedTextBox() ~= nil then\n\t\treturn\n\tend'), body.index(clean))
        # 0b30f7d8 round 16: the page close goes through closePage().
        self.assertLess(body.index(clean), body.index('\t\tclosePage()\n\t\tdetailGirlId = nil'))
        self.assertEqual(body.count('KeyCode.Escape and detail and detail.Visible'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
