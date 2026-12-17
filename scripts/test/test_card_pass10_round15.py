"""Pass 10 round 15: the tap page gets a base line across its lower edge."""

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


class CardPass10Round15(unittest.TestCase):
    def test_page_base_line(self) -> None:
        body = src(ART)
        clean = (
            '\tlocal pageBase = frame(page, "Page base", UDim2.fromScale(0.06, 0.985), UDim2.fromScale(0.88, 0.004), FRAME_INK)\n'
            '\tpageBase.BackgroundTransparency = 0.55\n'
            '\tpageBase.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('innerLine.Parent = inner'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local band = frame(page, "Page band"'))
        self.assertEqual(body.count('"Page base"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
