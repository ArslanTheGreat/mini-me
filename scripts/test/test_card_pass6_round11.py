"""Pass 6 round 11: the reveal title falls back to the girl id when the cleaned name is blank."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass6Round11(unittest.TestCase):
    def test_reveal_blank_name_fallback(self) -> None:
        body = src()
        pinned = (
            '\tlocal revealName = type(girl.name) == "string" and girl.name or ""\n'
            '\trevealName = string.gsub(revealName, "%c+", " ")\n'
            '\tcinemaName.Text = string.upper(revealName)'
        )
        clean = (
            '\tif not string.find(revealName, "%S") then\n'
            '\t\tcinemaName.Text = string.upper(tostring(girl.id))\n'
            '\tend'
        )
        self.assertIn(pinned + "\n" + clean, body)
        play = body[body.index("playReveal = function(girlId)"):body.index("revealChip.Activated:Connect")]
        self.assertIn(clean, play)
        self.assertLess(play.index(pinned), play.index(clean))
        self.assertEqual(body.count('string.find(revealName, "%S")'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
