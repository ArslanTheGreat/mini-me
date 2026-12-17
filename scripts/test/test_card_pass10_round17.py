"""Pass 10 round 17: the reveal chip text cannot keep control characters from an odd id."""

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


class CardPass10Round17(unittest.TestCase):
    def test_chip_control_cleanup(self) -> None:
        body = src(CLIENT)
        clean = (
            '\tif string.find(revealChip.Text, "%c") then\n'
            '\t\trevealChip.Text = string.gsub(revealChip.Text, "%c+", " ")\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('\t\trevealChip.Text = "New card: " .. chipId .. "  -  tap"\n\tend'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local chipViewW = (workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize.X) or 320'))
        self.assertEqual(body.count('string.find(revealChip.Text, "%c")'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
