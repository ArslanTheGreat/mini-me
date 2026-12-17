"""Pass 8 round 16: Claim.onPlayerAdded adds offline crew time to pending instead of overwriting it."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLAIM = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CLAIM.read_text(encoding="utf-8")
        self.added = self.raw[self.raw.index("local function onPlayerAdded"):self.raw.index("function Claim.start()")]

    def test_offline_share_is_added_to_existing_pending(self) -> None:
        self.assertIn("local cap = plot.rate * (Claim.OFFLINE_CAP / 60)", self.added)
        self.assertIn("plot.pending = math.min((plot.pending or 0) + math.min(Claim.OFFLINE_CAP, ago) / 60 * plot.rate, cap)", self.added)
        self.assertIn("if ago > 60 and plot.rate > 0 then", self.added)

    def test_old_overwrite_formula_is_gone(self) -> None:
        self.assertNotIn("plot.pending = math.min(Claim.OFFLINE_CAP, ago) / 60 * plot.rate", self.raw)
        self.assertEqual(1, self.added.count("plot.pending = math.min((plot.pending or 0) +"))

    def test_offline_credit_is_still_capped_and_text_refreshed(self) -> None:
        self.assertIn("setPendingText(plot)", self.added)
        self.assertLess(self.added.index("plot.pending = math.min((plot.pending or 0) +"), self.added.index("setPendingText(plot)"))
        self.assertIn("math.min(Claim.OFFLINE_CAP, math.max(0, os.time() - (lastSeen[player.UserId] or os.time())))", self.added)


if __name__ == "__main__":
    unittest.main()
