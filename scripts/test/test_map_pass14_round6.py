"""Pass 14 round 6: BetaClientLink.waitForFolder with a NaN or infinite timeout never ends because the deadline is not finite."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/BetaClientLink.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.wait = self.raw[self.raw.index("local function waitForFolder"):self.raw.index("local folder = nil")]
    def test_non_finite_timeout_is_clamped(self) -> None:
        self.assertIn("if timeout ~= timeout or timeout == math.huge or timeout == -math.huge or timeout <= 0 then", self.wait)
        self.assertIn("timeout = 0", self.wait)

    def test_timeout_guard_before_deadline(self) -> None:
        self.assertLess(self.wait.index("if timeout ~= timeout"), self.wait.index("local deadline = os.clock() + timeout"))

    def test_timeout_simulation(self) -> None:
        self.assertIn("if timeout ~= timeout or timeout == math.huge or timeout == -math.huge or timeout <= 0 then", self.wait)
        def normalise(timeout):
            if timeout != timeout or abs(timeout) == float("inf") or timeout <= 0:
                timeout = 0
            return timeout
        self.assertEqual(0, normalise(float("nan")))
        self.assertEqual(0, normalise(float("inf")))
        self.assertEqual(15, normalise(15))

if __name__ == "__main__":
    unittest.main()
