"""Pass 6 round 10: Escape also skips the reveal beside tap and Space."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass6Round10(unittest.TestCase):
    def test_reveal_escape_skip(self) -> None:
        body = src()
        clean = (
            "\t\tif input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch\n"
            "\t\t\tor input.KeyCode == Enum.KeyCode.Space or input.KeyCode == Enum.KeyCode.Escape then"
        )
        self.assertIn(clean, body)
        play = body[body.index("playReveal = function(girlId)"):body.index("revealChip.Activated:Connect")]
        self.assertIn(clean, play)
        self.assertLess(play.index("skipConn = UserInputService.InputBegan:Connect"), play.index(clean))
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
