"""Pass 11 round 14: TreeDepthClient resets its walk memory when the root or character changes."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
TREE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TreeDepthClient.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = TREE.read_text(encoding="utf-8")
        self.tick = self.raw[self.raw.index("local function tick(dt)"):self.raw.index("RunService.Heartbeat:Connect")]

    def test_last_root_is_tracked_and_a_new_root_clears_last_pos_before_the_step(self) -> None:
        self.assertIn("local lastRoot = nil", self.raw)
        self.assertIn("if lastRoot ~= root then", self.tick)
        guard = self.tick.index("if lastRoot ~= root then")
        reset = self.tick.index("lastPos = nil", guard)
        moved = self.tick.index("local moved = 0")
        early = self.tick.index("if not cam or not root then")
        prune = self.tick.index("prune()")
        self.assertLess(early, guard)
        self.assertLess(guard, reset)
        self.assertLess(reset, moved, "the root change reset must happen before the moved distance is measured")
        self.assertLess(reset, prune)
        self.assertIn("lastRoot = root", self.tick[guard:reset])

    def test_character_removing_clears_the_walk_memory_for_the_next_respawn(self) -> None:
        self.assertIn("player.CharacterRemoving:Connect(function()", self.raw)
        removal = self.raw[self.raw.index("player.CharacterRemoving:Connect(function()"):]
        removal = removal[:removal.index("end)")]
        self.assertIn("lastPos = nil", removal)
        self.assertIn("lastRoot = nil", removal)

    def test_a_respawn_gap_is_not_measured_as_walking_speed(self) -> None:
        source_has_reset = "if lastRoot ~= root then" in self.tick and "lastPos = nil" in self.tick
        self.assertTrue(source_has_reset, "TreeDepthClient must clear lastPos on a root change")
        last_pos = (0.0, 0.0)
        last_root = "old"
        speeds = []
        for root, pos in (("new", (400.0, 800.0)), ("new", (400.0, 801.0))):
            if last_root != root:
                last_root = root
                last_pos = None
            if last_pos is not None:
                dx = pos[0] - last_pos[0]
                dz = pos[1] - last_pos[1]
                speeds.append((dx * dx + dz * dz) ** 0.5 / 0.12)
            else:
                speeds.append(0.0)
            last_pos = pos
        self.assertEqual(0.0, speeds[0], "the first tick on a new root must not count as walking")
        self.assertGreater(speeds[1], 3.0, "a real step after the reset still reads as walking")


if __name__ == "__main__":
    unittest.main()
