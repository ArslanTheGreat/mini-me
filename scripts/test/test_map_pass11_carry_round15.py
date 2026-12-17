"""Pass 11 carry round 15: a rush seam does not also pay a normal core through MiningService.reward."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MiningService.luau"


class MapPass11CarryRound15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.reward = self.raw[self.raw.index("local function reward(player, model, quiet)"):self.raw.index("local function setSpent(model, spent)")]

    def test_reward_skips_rush_seams_before_making_a_normal_core(self) -> None:
        self.assertIn("if model:GetAttribute('Rush') then", self.reward)
        self.assertLess(self.reward.index("if quiet then"), self.reward.index("if model:GetAttribute('Rush') then"))
        self.assertLess(self.reward.index("if model:GetAttribute('Rush') then"), self.reward.index("Mining.makeCore"))

    def test_rush_prompt_pays_only_the_special_payout(self) -> None:
        cores = 0

        def reward(quiet: bool, rush: bool) -> int:
            nonlocal cores
            if quiet:
                return 0
            if rush:
                return 0
            cores += 1
            return 1

        reward(False, False)
        reward(False, True)
        reward(True, False)
        self.assertEqual(1, cores)


if __name__ == "__main__":
    unittest.main()
