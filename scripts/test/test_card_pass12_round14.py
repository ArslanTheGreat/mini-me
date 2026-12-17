"""Pass 12 round 14: Escape clears the stored detail id before closing detail."""

from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass12Round14(unittest.TestCase):
    def test_escape_detail_id_clear(self) -> None:
        body = src(CLIENT)
        clean = '\tif input.KeyCode == Enum.KeyCode.Escape then\n\t\tdetailGirlId = nil\n\tend'
        self.assertIn(clean, body)
        self.assertLess(body.index('\tif processed or UserInputService:GetFocusedTextBox() ~= nil then\n\t\treturn\n\tend\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tif input.KeyCode == Enum.KeyCode.Escape and detail and detail.Visible then'))
        self.assertEqual(body.count('if input.KeyCode == Enum.KeyCode.Escape then\n\t\tdetailGirlId = nil'), 1)
        self.assertIn('if input.KeyCode == Enum.KeyCode.Escape and detail and detail.Visible then\n\t\tdetail.Visible = false', body)
        self.assertEqual(CLIENT.read_text(encoding='utf-8'), MAP_CLIENT.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
