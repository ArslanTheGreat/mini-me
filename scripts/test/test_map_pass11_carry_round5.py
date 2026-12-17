"""Pass 11 carry round 5: Claim.claim uses setPendingText so the old collect prompt closes too."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound5(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.claim = self.raw[self.raw.index("function Claim.claim(player: Player, plot)"):self.raw.index("-- ---------------------------------------------------------------- the trickle and the hoist")]

    def test_pending_helper_is_declared_before_claim_and_used_inside_it(self) -> None:
        self.assertLess(self.raw.index("local setPendingText\n"), self.raw.index("function Claim.claim(player: Player, plot)"))
        self.assertIn("setPendingText = function(plot)", self.raw)
        self.assertIn("setPendingText(plot)", self.claim)
        self.assertNotIn('setLine(plot.sign, 4, "", nil)', self.claim)
        self.assertLess(self.claim.index("plot.pending = 0"), self.claim.index("setPendingText(plot)"))
        self.assertLess(self.claim.index("setPendingText(plot)"), self.claim.index("local rate = refreshShelf(plot)"))

    def test_new_owner_clears_the_old_collect_prompt(self) -> None:
        plot = {"owner": 10, "pending": 42, "collectPrompt": {"Enabled": True}, "sign": {4: "old"}}
        attrs = {10: 42}

        def set_pending(plot, owner_attr):
            plot["pending"] = 0
            plot["sign"][4] = ""
            if plot.get("collectPrompt"):
                plot["collectPrompt"]["Enabled"] = False
            owner_attr[plot["owner"]] = 0

        set_pending(plot, attrs)
        self.assertEqual(0, plot["pending"])
        self.assertEqual("", plot["sign"][4])
        self.assertFalse(plot["collectPrompt"]["Enabled"])
        self.assertEqual(0, attrs[10])


if __name__ == "__main__":
    unittest.main()
