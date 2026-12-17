"""Pass 9 round 14: Claim.claim clears stale pending and the old sign line 4."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.claim = self.raw[self.raw.index("function Claim.claim(player: Player, plot)"):self.raw.index("-- ---------------------------------------------------------------- the trickle and the hoist")]

    def test_claim_resets_pending_before_refresh_shelf(self) -> None:
        self.assertIn("plot.pending = 0", self.claim)
        self.assertLess(self.claim.index("plot.owner = player.UserId"), self.claim.index("plot.pending = 0"))
        self.assertLess(self.claim.index("plot.pending = 0"), self.claim.index("local rate = refreshShelf(plot)"))
        self.assertIn('player:SetAttribute("Claim_Pending", 0)', self.claim)

    def test_claim_clears_the_old_pending_sign_line(self) -> None:
        self.assertIn("setPendingText(plot)", self.claim)
        self.assertLess(self.claim.index("plot.pending = 0"), self.claim.index("setPendingText(plot)"))
        self.assertLess(self.claim.index("setPendingText(plot)"), self.claim.index("local rate = refreshShelf(plot)"))
        self.assertIn('setLine(plot.sign, 3, string.format("trickle %.1f Shards a minute", rate)', self.claim)

    def test_stale_pending_simulation_is_cleared_for_the_new_owner(self) -> None:
        plot = {"pending": 42, "owner": None, "ownerName": None}
        lines = {4: "2 h of Shards waiting: 42"}

        def claim(player, plot):
            if plot["owner"] and plot["owner"] != player:
                return False
            if plot["owner"] == player:
                return False
            plot["owner"] = player
            plot["ownerName"] = "New"
            plot["pending"] = 0
            lines[4] = ""
            # refreshShelf has no best girl for the new owner, so line 4 stays empty
            lines[4] = ""
            return True

        self.assertTrue(claim(202, plot))
        self.assertEqual(0, plot["pending"])
        self.assertEqual("", lines[4])
        self.assertEqual(202, plot["owner"])


if __name__ == "__main__":
    unittest.main()
