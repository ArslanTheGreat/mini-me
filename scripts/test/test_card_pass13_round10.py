"""Pass 13 round 10: the selected family filter reads bold, so the active filter stands out at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass13Round10(unittest.TestCase):
    def test_filter_selected_bold(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        self.assertIn('b.Font = if name == "ALL" then Enum.Font.BuilderSansBold else Enum.Font.BuilderSans', body)
        self.assertIn('fb.Font = if fname == familyFilter then Enum.Font.BuilderSansBold else Enum.Font.BuilderSans', body)
        self.assertLess(body.index('stroke.Color = (fname == familyFilter)'), body.index('fb.Font = if fname == familyFilter'))
        self.assertEqual(body.count('fb.Font = if fname == familyFilter'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
