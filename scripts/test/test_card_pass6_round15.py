"""Pass 6 round 15: the reveal name steps down in size on narrow phones."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass6Round15(unittest.TestCase):
    def test_reveal_name_narrow_size(self) -> None:
        body = src()
        clean = (
            "\tlocal camName = workspace.CurrentCamera\n"
            "\tlocal nameW = (camName and camName.ViewportSize.X) or 320\n"
            "\tif nameW ~= nameW or nameW < 1 then\n"
            "\t\tnameW = 320\n"
            "\tend\n"
            "\tcinemaName.TextSize = if nameW < 300 then 20 elseif nameW < 360 then 23 else 26"
        )
        self.assertIn(clean, body)
        self.assertIn("cinemaName.TextSize = 26", body)
        play = body[body.index("playReveal = function(girlId)"):body.index("revealChip.Activated:Connect")]
        self.assertIn(clean, play)
        self.assertLess(play.index('string.find(revealName, "%S")'), play.index(clean))
        self.assertLess(play.index(clean), play.index("cinema.Visible = true"))
        self.assertEqual(body.count("cinemaName.TextSize = if nameW"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
