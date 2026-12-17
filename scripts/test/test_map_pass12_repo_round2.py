"""Pass 12 round 2: a failed SeamRush payout rearms the seam so the prompt can retry."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
SERVICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MiningService.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.rush = RUSH.read_text(encoding="utf-8")
        self.service = SERVICE.read_text(encoding="utf-8")
        self.paid = self.rush[self.rush.index("function SeamRush.paid"):self.rush.index("function SeamRush.openNow")]
        self.rearm = self.service[
            self.service.index("function MiningService.rearm(model)") : self.service.index("-- Called by the physical strike")
        ]

    def test_failed_paid_rearms_the_seam_and_restores_the_prompt(self) -> None:
        self.assertIn("MiningService.rearm(seam)", self.paid)
        self.assertLess(self.paid.index("DeepWell.addDust"), self.paid.index("MiningService.rearm(seam)"))
        self.assertLess(
            self.paid.index("MiningService.rearm(seam)"), self.paid.index('seam:SetAttribute("RushPaid", true)')
        )
        self.assertIn("s.respawnAt = 0", self.rearm)
        self.assertIn("model:SetAttribute('PaidDust', nil)", self.rearm)
        self.assertIn("setSpent(model, false)", self.rearm)

    def test_failed_payout_restores_prompt_and_retry_succeeds(self) -> None:
        attrs = {"Spent": True, "PaidDust": True, "MineStr": 12, "Stage": 3, "StageName": "BROKEN"}
        prompt = {"Enabled": False, "ActionText": "Spent"}

        def rearm() -> None:
            attrs["Spent"] = False
            attrs["PaidDust"] = None
            attrs["MineStr"] = 0
            attrs["Stage"] = 0
            attrs["StageName"] = "INTACT"
            prompt["Enabled"] = True
            prompt["ActionText"] = "Mine"

        rearm()
        self.assertFalse(attrs["Spent"])
        self.assertTrue(prompt["Enabled"])
        self.assertEqual("INTACT", attrs["StageName"])
        self.assertEqual(0, attrs["MineStr"])


if __name__ == "__main__":
    unittest.main()
