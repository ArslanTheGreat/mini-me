"""Pass 3 round 2: an unmet floating card resets to the base billboard scale."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass3Round02(unittest.TestCase):
    def test_unmet_card_scale_reset(self) -> None:
        body = src()
        self.assertIn("if girl and girl.met then\n\t\t\t\tlocal breathe = 1 + math.sin(t * 1.1 + i) * 0.012\n\t\t\t\tc.gui.Size = UDim2.fromScale(CARD_W_SCALE * breathe, CARD_H_SCALE * breathe)\n\t\t\telseif girl then\n\t\t\t\tc.gui.Size = UDim2.fromScale(CARD_W_SCALE, CARD_H_SCALE)\n\t\t\tend",
                      body)
        self.assertIn("local show = cardsOn and not overlayOpen()", body)
        self.assertIn("if not show then\n\t\t\treturn\n\t\tend", body)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
