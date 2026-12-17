"""Pass 11 round 14: a long ability sentence keeps an end guard in its description box."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass11Round14(unittest.TestCase):
    def test_sentence_truncate(self) -> None:
        body = src(ART)
        clean = (
            '\tsentence.TextWrapped = true\n'
            '\tsentence.TextTruncate = Enum.TextTruncate.AtEnd\n'
            '\tsentence.TextYAlignment = Enum.TextYAlignment.Top'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('local sentence = text(page, "Ability sentence"'), body.index(clean))
        self.assertLess(body.index(clean), body.index('sentence.ZIndex = 5'))
        self.assertEqual(body.count('sentence.TextTruncate = Enum.TextTruncate.AtEnd'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
