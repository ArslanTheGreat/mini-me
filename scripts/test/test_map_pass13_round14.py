"""Pass 13 round 14: SeamRush.start sets started before reading cavern.TIERS, so a first call without cavern permanently leaves cavernTiers nil."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/SeamRush.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round14(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.start = raw[raw.index("function SeamRush.start("):raw.index("function SeamRush.start(") + 1200]

    def test_tiers_are_set_before_started(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("if not cavernTiers then", self.start)
        self.assertLess(self.start.index("if cavern and cavern.TIERS then"), self.start.index("if not cavernTiers then"))
        self.assertLess(self.start.index("if not cavernTiers then"), self.start.index("started = true"))

    def test_started_is_set_before_connect(self) -> None:
        self.assertLess(self.start.index("started = true"), self.start.index("Players.PlayerRemoving:Connect"))
        self.assertLess(self.start.index("cavernTiers = cavern.TIERS"), self.start.index("started = true"))
        self.assertLess(self.start.index("if not cavernTiers then"), self.start.index("started = true"))

    def test_missing_cavern_first_then_retry_simulation(self) -> None:
        self.assertLess(self.start.index("cavernTiers = cavern.TIERS"), self.start.index("started = true"))
        started, tiers, runs = False, None, 0
        def start(cavern):
            nonlocal started, tiers, runs
            if started:
                return
            if cavern and cavern.get("TIERS"):
                tiers = cavern["TIERS"]
            if not tiers:
                return
            started = True
            runs += 1
        start(None)
        start({"TIERS": ["timber"]})
        start({"TIERS": ["vault"]})
        self.assertEqual((1, ["timber"], True), (runs, tiers, started))


if __name__ == "__main__":
    unittest.main()
