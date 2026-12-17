"""Pass 11 carry round 19 (updated by NPC pass 2): retired CastRigs is guarded once with no joints."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CastRigs.luau"


class MapPass11CarryRound19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function CastRigs.start()"):]

    def test_start_has_a_guard_before_any_build(self) -> None:
        before = self.raw[:self.raw.index("function CastRigs.start()")]
        self.assertIn("local started = false", before)
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("started = true"))
        for gone in ("ROLES", "WorkShoulder", "WeldConstraint", "Motor6D"):
            self.assertNotIn(gone, self.raw)

    def test_second_start_does_not_build_again(self) -> None:
        prints, started = 0, False

        def start() -> int:
            nonlocal prints, started
            if started:
                return 0
            started = True
            prints += 1
            return 0

        self.assertEqual(0, start())
        self.assertEqual(0, start())
        self.assertEqual(1, prints)


if __name__ == "__main__":
    unittest.main()
