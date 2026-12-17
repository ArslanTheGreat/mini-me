"""Pass 13 round 7: GirlUltimate.start marks _started before the remotes and handlers are built, so a throw leaves the module permanently unstartable."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/GirlUltimate.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round7(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.start = raw[raw.index("function GirlUltimate.start()"):raw.index("return GirlUltimate\nend", raw.index("function GirlUltimate.start()")) + len("return GirlUltimate\nend")]

    def test_started_is_not_marked_before_the_remote(self) -> None:
        self.assertIn("GirlUltimate._started = true", self.start)
        self.assertLess(self.start.index("local remote = ReplicatedStorage"), self.start.index("GirlUltimate._started = true"))

    def test_started_is_marked_after_the_contract_is_live(self) -> None:
        self.assertLess(self.start.index('workspace:SetAttribute("HG_UltContract"'), self.start.index("GirlUltimate._started = true"))
        self.assertLess(self.start.index("GirlUltimate._started = true"), self.start.rindex("return GirlUltimate"))

    def test_failed_wiring_leaves_start_retryable_simulation(self) -> None:
        self.assertLess(self.start.index("fire.OnServerEvent:Connect"), self.start.index("GirlUltimate._started = true"))
        started, runs = False, 0
        def start(fail):
            nonlocal started, runs
            if started:
                return
            runs += 1
            if fail:
                return
            started = True
        start(True)
        start(False)
        start(False)
        self.assertEqual((2, True), (runs, started))


if __name__ == "__main__":
    unittest.main()
