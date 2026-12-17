"""Pass 5 round 13: the reveal name is built from a string-only, control-cleaned girl name."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass5Round13(unittest.TestCase):
    def test_reveal_name_safe_clean(self) -> None:
        body = src()
        clean = (
            '\tlocal revealName = type(girl.name) == "string" and girl.name or ""\n'
            '\trevealName = string.gsub(revealName, "%c+", " ")\n'
            '\tcinemaName.Text = string.upper(revealName)'
        )
        self.assertIn(clean, body)
        self.assertNotIn("cinemaName.Text = string.upper(girl.name)", body)
        play = body[body.index("playReveal = function(girlId)"):body.index("revealChip.Activated:Connect")]
        self.assertIn(clean, play)
        self.assertLess(play.index("local revealName ="), play.index("cinemaName.Text = string.upper(revealName)"))
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
