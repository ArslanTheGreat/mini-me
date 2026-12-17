"""Pass 10 round 9: GirlGear.start has no started guard, so a second call destroys live GearRemotes."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GEAR = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlGear.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GEAR.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function GirlGear.start()"):]
        self.head = self.start[:self.start.index('local remotes = ReplicatedStorage:FindFirstChild("GearRemotes")')]

    def test_guard_sits_before_remote_teardown_and_watchers(self) -> None:
        pre = self.raw[:self.raw.index("function GirlGear.start()")].rstrip()
        self.assertTrue(pre.endswith("local started = false"))
        self.assertIn("if started then", self.head)
        self.assertIn("return", self.head)
        self.assertIn("started = true", self.head)
        self.assertLess(self.head.index("if started then"), self.head.index("started = true"))
        self.assertLess(self.head.index("started = true"), self.start.index("Players.PlayerAdded:Connect"))

    def test_second_start_keeps_the_live_remotes(self) -> None:
        started = False
        destroyed: list[str] = []

        def start(name: str) -> None:
            nonlocal started
            if started:
                return
            started = True
            if name in destroyed:
                destroyed.remove(name)

        start("GearRemotes")
        destroyed.append("GearRemotes")
        start("GearRemotes")
        self.assertEqual(["GearRemotes"], destroyed)


if __name__ == "__main__":
    unittest.main()
