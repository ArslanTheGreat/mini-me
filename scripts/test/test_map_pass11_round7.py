"""Pass 11 round 8: People heartbeat prunes tracked entries for destroyed models."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "People.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.heart = self.raw[self.raw.index("RunService.Heartbeat:Connect(function(dt)"):]

    def test_heartbeat_prunes_dead_entries_before_the_tick_loop(self) -> None:
        self.assertIn("for index = #tracked, 1, -1 do", self.heart)
        self.assertIn("if not entry.model.Parent then", self.heart)
        self.assertIn("table.remove(tracked, index)", self.heart)
        self.assertLess(
            self.heart.index("for index = #tracked, 1, -1 do"),
            self.heart.index("for _, entry in ipairs(tracked) do"),
        )
        self.assertLess(
            self.heart.index("if not entry.model.Parent then"),
            self.heart.index("table.remove(tracked, index)"),
        )

    def test_dead_model_continue_skip_is_gone(self) -> None:
        self.assertNotIn("continue", self.heart)
        self.assertNotIn("if not model.Parent then", self.heart[: self.heart.index("for _, entry in ipairs(tracked) do")])

    def test_prune_simulation_keeps_only_live_models(self) -> None:
        self.assertIn("table.remove(tracked, index)", self.heart)
        tracked = [
            {"model": {"name": "old_1", "Parent": None}},
            {"model": {"name": "live_1", "Parent": True}},
            {"model": {"name": "old_2", "Parent": None}},
            {"model": {"name": "live_2", "Parent": True}},
        ]

        def heartbeat() -> None:
            index = len(tracked)
            while index >= 1:
                if not tracked[index - 1]["model"]["Parent"]:
                    del tracked[index - 1]
                index -= 1

        heartbeat()
        self.assertEqual(["live_1", "live_2"], [e["model"]["name"] for e in tracked])
        heartbeat()
        self.assertEqual(2, len(tracked))
        for i in range(9):
            tracked.append({"model": {"name": f"new_{i}", "Parent": True}})
        for i in range(9):
            tracked.append({"model": {"name": f"dead_{i}", "Parent": None}})
        heartbeat()
        self.assertEqual(11, len(tracked))
        self.assertTrue(all(e["model"]["Parent"] for e in tracked))


if __name__ == "__main__":
    unittest.main()
