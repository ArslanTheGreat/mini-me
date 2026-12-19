"""Card companion normal-play default: the floating shoulder card starts on; B toggles both ways.

The overlay rule stays: a floating card never shows over a reveal card, the cinema, the Deep Well
reveal or an open edge panel. TEST ONLY, 0 Studio Play frames.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


class CardCompanionDefault(unittest.TestCase):
    def test_default_on_toggle_and_overlay_rule(self) -> None:
        beta = BETA.read_text(encoding="utf-8")
        mapped = MAP.read_text(encoding="utf-8")
        self.assertEqual(beta, mapped, "BETA and map GirlCompanions.luau must be byte-identical")
        for body in (beta, mapped):
            self.assertEqual(body.count("local cardsOn = true"), 1)
            self.assertNotIn("local cardsOn = false", body)
            self.assertIn("if input.KeyCode == Enum.KeyCode.B then", body)
            self.assertIn("cardsOn = not cardsOn", body)
            self.assertGreaterEqual(body.count("local show = cardsOn and not overlayOpen()"), 3)
            for token in (
                "local function overlayOpen(): boolean",
                'pg:GetAttribute("EdgeMenu")',
                'pg:GetAttribute("HG_RevealCardOpen") == true',
                'shown("VillageReveal", "Card")',
                'shown("GirlCards", "Reveal")',
                'shown("DeepWellGui", "Reveal")',
            ):
                self.assertIn(token, body, token)
        # The old default false pin must not remain in the source.
        self.assertNotIn("cardsOn = false", beta)


if __name__ == "__main__":
    unittest.main(verbosity=2)
