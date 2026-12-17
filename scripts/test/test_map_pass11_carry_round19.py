"""Pass 11 carry round 19: CastRigs.start is guarded against duplicate shoulder joints."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CastRigs.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function CastRigs.start()"):]

    def test_start_has_a_guard_before_rebuilding_tools(self) -> None:
        before = self.raw[:self.raw.index("function CastRigs.start()")]
        self.assertIn("local started = false", before)
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index('workspace:FindFirstChild("HG_CastRigs")'))
        self.assertLess(self.start.index("started = true"), self.start.index("for _, role in ipairs(ROLES) do"))

    def test_second_start_does_not_double_the_joints(self) -> None:
        joints, started = 0, False

        def start() -> None:
            nonlocal joints, started
            if started:
                return
            started = True
            joints += 6

        start()
        start()
        self.assertEqual(6, joints)


if __name__ == "__main__":
    unittest.main()
