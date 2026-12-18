"""Pass 12 round 8: the selected filter rim drops gold for neutral stone."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass12Round08(unittest.TestCase):
    def test_filter_selected_stone(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        self.assertIn('st.Color = (name == "ALL") and Color3.fromRGB(214, 201, 176) or Color3.fromRGB(70, 62, 58)', body)
        self.assertIn('stroke.Color = (fname == familyFilter) and Color3.fromRGB(214, 201, 176) or Color3.fromRGB(70, 62, 58)', body)
        self.assertEqual(body.count('Color3.fromRGB(214, 201, 176)'), 8)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
