"""Pass 7 round 19: card tap buttons on the party edge and grid do not auto-tint on press."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass7Round19(unittest.TestCase):
    def test_button_auto_colour_off(self) -> None:
        body = src()
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        page = body.split("function drawPageNow()", 1)[1].split("-- ---------------------------------------------------------------- the reveal cinematic", 1)[0]
        self.assertIn('button.Text = ""\n\t\tbutton.AutoButtonColor = false\n\t\tbutton.Parent = slot', draw)
        self.assertIn('button.Text = ""\n\t\t\t\t\tbutton.AutoButtonColor = false\n\t\t\t\t\tbutton.Parent = slot', page)
        self.assertEqual(body.count("button.AutoButtonColor = false"), 2)
        self.assertNotIn("button.AutoButtonColor = true", body)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
