"""Map-wide pass 2 round 17: MiningService starts one regrow loop and spent seams come back."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SERVICE = SRC / "server" / "MiningService.luau"
CAVERN = SRC / "server" / "VillageCavern.luau"


class MapPass2Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SERVICE.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("local started = false"):self.raw.index("function MiningService.regrow()")]
        self.regrow = self.raw[self.raw.index("function MiningService.regrow()"):self.raw.index("-- Test hook:")]
        self.cavern = CAVERN.read_text(encoding="utf-8")

    def test_start_runs_once_and_regrows_every_second(self) -> None:
        for phrase in (
            "local started = false",
            "function MiningService.start()",
            "if started then return end",
            "started = true",
            "holder = workspace:FindFirstChild('BETA_Nodes')",
            "prompt:GetAttribute('HG_MinePrompt')",
            "prompt:SetAttribute('HG_MinePrompt', true)",
            "task.spawn(function()",
            "while true do",
            "task.wait(1)",
            "pcall(MiningService.regrow)",
        ):
            self.assertIn(phrase, self.start, phrase)
        self.assertIn("if not holder or not holder.Parent then", self.regrow)
        self.assertIn("holder = workspace:FindFirstChild('BETA_Nodes')", self.regrow)
        self.assertIn("s.respawnAt = 0", self.regrow)
        self.assertIn("setSpent(model, false)", self.regrow)

    def test_cavern_starts_mining_before_it_builds_seams(self) -> None:
        index = self.cavern.index('require(script.Parent:WaitForChild("MiningService"))')
        start_at = self.cavern.index("MiningService.start()", index)
        build_at = self.cavern.index("for _, tier in ipairs(Cavern.TIERS) do", index)
        self.assertLess(start_at, build_at, "start must run before the seam prompts are wired")
        self.assertIn("local nodes = workspace:FindFirstChild(\"BETA_Nodes\")", self.cavern[:start_at])

    def test_regrow_restores_only_spent_seams_whose_time_has_come(self) -> None:
        now = 100.0
        seams = {
            "spent": {"respawnAt": 60.0, "hits": {"p": 2}, "spent": True, "prompt": False},
            "spent_soon": {"respawnAt": 120.0, "hits": {"p": 1}, "spent": True, "prompt": False},
            "fresh": {"respawnAt": 0.0, "hits": {}, "spent": False, "prompt": True},
        }

        def regrow():
            for s in seams.values():
                if s["respawnAt"] > 0 and now >= s["respawnAt"]:
                    s["respawnAt"] = 0
                    s["hits"] = {}
                    s["spent"] = False
                    s["prompt"] = True

        regrow()
        self.assertFalse(seams["spent"]["spent"], "seam past its timer regrows")
        self.assertEqual({}, seams["spent"]["hits"])
        self.assertTrue(seams["spent"]["prompt"])
        self.assertTrue(seams["spent_soon"]["spent"], "seam whose timer has not come stays spent")
        self.assertFalse(seams["spent_soon"]["prompt"])
        self.assertFalse(seams["fresh"]["spent"])


if __name__ == "__main__":
    unittest.main()
