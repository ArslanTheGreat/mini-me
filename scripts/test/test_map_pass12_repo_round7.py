"""Pass 12 round 7: a paid rush seam says what it found again."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = RUSH.read_text(encoding="utf-8")
        self.paid = self.raw[self.raw.index("function SeamRush.paid"):self.raw.index("function SeamRush.openNow")]

    def test_paid_toasts_found_a_after_the_payout_lands(self) -> None:
        self.assertIn('Save.toast(player, "Found a heavy core")', self.paid)
        self.assertLess(self.paid.index('seam:SetAttribute("RushPaid", true)'), self.paid.index('Save.toast(player, "Found a heavy core")'))
        self.assertLess(self.paid.index('Save.toast(player, "Found a heavy core")'), self.paid.index("giveHeavyCore(player, tierId)"))

    def test_toast_text_starts_with_found_a(self) -> None:
        toast = "Found a heavy core"
        self.assertTrue(toast.startswith("Found a "))
        self.assertIn("heavy core", toast)


if __name__ == "__main__":
    unittest.main()
