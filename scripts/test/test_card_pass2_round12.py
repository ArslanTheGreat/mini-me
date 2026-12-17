"""Pass 2 round 12: dark text stroke on the name keeps letters crisp at small sizes."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


class CardPass2Round12(unittest.TestCase):
    def test_name_stroke(self) -> None:
        body = src()
        self.assertIn("nameLabel.TextStrokeColor3 = TITLE_BAR_INK", body)
        self.assertIn("nameLabel.TextStrokeTransparency = 0.6", body)
        self.assertIn("nameLabel.TextWrapped = true", body)
        self.assertIn("nameLabel.TextTruncate = Enum.TextTruncate.None", body)
        self.assertIn('nameLabel:SetAttribute("NameSize", nameLabel.TextSize)', body)
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
