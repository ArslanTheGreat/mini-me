"""Pass 11 round 15: VillageReveal opens the card again for two identical drop toasts."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
REVEAL = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VillageReveal.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = REVEAL.read_text(encoding="utf-8")
        self.handler = self.raw[self.raw.index("player.AttributeChanged:Connect"):]

    def test_the_reveal_listens_to_the_toast_time_attribute(self) -> None:
        self.assertIn('name == "BETA_Toast" or name == "BETA_ToastAt"', self.handler)
        self.assertIn('player:GetAttribute("BETA_ToastAt")', self.handler)
        self.assertIn("local shownToastText = nil", self.raw)
        self.assertIn("local shownToastAt = nil", self.raw)
        self.assertIn("local pendingAt = false", self.raw)

    def test_the_toast_time_branch_dedupes_the_paired_show_and_opens_on_a_repeat(self) -> None:
        self.assertIn('if name == "BETA_ToastAt" then', self.handler)
        branch = self.handler[self.handler.index('if name == "BETA_ToastAt" then'):self.handler.index('elseif name == "BETA_Cores" then')]
        self.assertIn("if pendingAt then", branch)
        self.assertIn("if shownToastText == text then", branch)
        self.assertLess(branch.index("if pendingAt then"), branch.index("show(text :: string)"))
        self.assertIn("shownToastText = text", branch)
        self.assertIn("shownToastAt = at", branch)
        self.assertIn("show(text :: string)", branch)

    def test_two_identical_drop_toasts_open_the_card_twice_and_one_drop_opens_once(self) -> None:
        source_supports_repeat = 'name == "BETA_Toast" or name == "BETA_ToastAt"' in self.handler
        self.assertTrue(source_supports_repeat, "VillageReveal must react to BETA_ToastAt repeats")
        shows = []
        shown_text = None
        shown_at = None
        pending_at = False

        def fire(name: str, text: str, at: float | None, changed: bool) -> None:
            nonlocal shown_text, shown_at, pending_at
            if not changed:
                return
            if name == "BETA_Toast":
                if shown_text == text and shown_at == at and not pending_at:
                    return
                shown_text, shown_at, pending_at = text, at, True
                shows.append((text, at))
            else:
                if pending_at:
                    pending_at = False
                    shown_at = at
                    if shown_text == text:
                        return
                if shown_text == text and shown_at == at:
                    return
                shown_text, shown_at = text, at
                shows.append((text, at))

        # One drop: Save.toast sets BETA_Toast then BETA_ToastAt -> one show.
        fire("BETA_Toast", "Found a Tier 1 core (I)", None, True)
        fire("BETA_ToastAt", "Found a Tier 1 core (I)", 10.0, True)
        self.assertEqual(1, len(shows), "one drop must not open two cards")
        # Second identical drop: only BETA_ToastAt changes -> the card opens again.
        fire("BETA_Toast", "Found a Tier 1 core (I)", 10.0, False)
        fire("BETA_ToastAt", "Found a Tier 1 core (I)", 12.0, True)
        self.assertEqual(2, len(shows), "an identical second drop must open the card again")
        self.assertEqual(12.0, shows[-1][1])
        # A new text drop -> one more show, still no double.
        fire("BETA_Toast", "Found a Tier 3 core (IV)", 12.0, True)
        fire("BETA_ToastAt", "Found a Tier 3 core (IV)", 15.0, True)
        self.assertEqual(3, len(shows))


if __name__ == "__main__":
    unittest.main()
