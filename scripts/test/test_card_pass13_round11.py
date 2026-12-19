"""Pass 13 round 11: the selected family filter gets a stronger stone fill."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass13Round11(unittest.TestCase):
    def test_filter_selected_fill(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        self.assertIn('b.BackgroundColor3 = if name == "ALL" then Color3.fromRGB(40, 34, 30) else Color3.fromRGB(26, 22, 26)', body)
        self.assertIn('fb.BackgroundColor3 = if fname == familyFilter then Color3.fromRGB(40, 34, 30) else Color3.fromRGB(26, 22, 26)', body)
        self.assertLess(body.index('stroke.Color = (fname == familyFilter)'), body.index('fb.BackgroundColor3 = if fname == familyFilter'))
        self.assertEqual(body.count('fb.BackgroundColor3 = if fname == familyFilter'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
