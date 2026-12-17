"""Pass 11 round 6: CreatureSkin.start guards a second watcher and a second crest loop."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureSkin.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Skin.start()"):]

    def test_start_guard_returns_crest_count(self) -> None:
        self.assertIn("local started = false", self.raw)
        self.assertIn("if started then", self.start)
        self.assertIn("return #crests", self.start)
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("started = true"))
        self.assertLess(self.start.index("started = true"), self.start.index("scan()"))

    def test_guard_precedes_the_one_watcher_and_one_heartbeat(self) -> None:
        self.assertIn("started = true", self.start)
        set_true = self.start.index("started = true")
        self.assertLess(set_true, self.start.index("workspace.DescendantAdded:Connect"))
        self.assertLess(set_true, self.start.index("RunService.Heartbeat:Connect"))
        self.assertEqual(1, self.start.count("workspace.DescendantAdded:Connect"))
        self.assertEqual(1, self.start.count("RunService.Heartbeat:Connect"))

    def test_second_start_simulation_adds_no_watcher_or_loop(self) -> None:
        self.assertIn("return #crests", self.start)
        state = {"started": False, "crests": 5, "watchers": 0, "heartbeats": 0}

        def start() -> int:
            if state["started"]:
                return state["crests"]
            state["started"] = True
            state["watchers"] += 1
            state["heartbeats"] += 1
            return state["crests"]

        self.assertEqual(5, start())
        self.assertEqual(5, start())
        self.assertEqual(1, state["watchers"])
        self.assertEqual(1, state["heartbeats"])


if __name__ == "__main__":
    unittest.main()
