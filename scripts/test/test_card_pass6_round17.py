"""Pass 6 round 17: starting a new reveal disconnects any old reveal heartbeat."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass6Round17(unittest.TestCase):
    def test_reveal_disconnects_old_heartbeat(self) -> None:
        body = src()
        play = body[body.index("playReveal = function(girlId)"):body.index("revealChip.Activated:Connect")]
        clean = "\tif cinemaConn then\n\t\tcinemaConn:Disconnect()\n\t\tcinemaConn = nil\n\tend"
        self.assertIn(clean, play)
        self.assertLess(play.index("skipConn = nil"), play.index(clean))
        self.assertLess(play.index(clean), play.index("cinemaCard:ClearAllChildren()"))
        self.assertLess(play.index(clean), play.index("cinemaConn = RunService.Heartbeat:Connect"))
        self.assertEqual(play.count("cinemaConn:Disconnect()"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
