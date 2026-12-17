"""Pass 14 round 10: DayCycle.start sets running=true before the first apply and Heartbeat connection, so a throw leaves the cycle unstartable."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/DayCycle.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function DayCycle.start()"):self.raw.index("function DayCycle.stop()")]
    def test_running_set_after_first_apply(self) -> None:
        self.assertLess(self.start.index("DayCycle.apply(hourNow, true)"), self.start.index("running = true"))

    def test_running_set_after_heartbeat_connect(self) -> None:
        self.assertLess(self.start.index("connection = RunService.Heartbeat:Connect"), self.start.index("running = true"))

    def test_failed_start_remains_retryable_simulation(self) -> None:
        self.assertLess(self.start.index("DayCycle.apply(hourNow, true)"), self.start.index("running = true"))
        running = False
        def start(fail):
            if running:
                return False
            if fail:
                raise RuntimeError("apply failed")
            return True
        try:
            start(True)
        except RuntimeError:
            pass
        self.assertFalse(running)
        self.assertTrue(start(False))

if __name__ == "__main__":
    unittest.main()
