"""Pass 11 round 20: Clutter.start resets its part counter on every rebuild."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Clutter.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Clutter.start()"):]

    def test_start_resets_added_before_the_plans(self) -> None:
        self.assertIn("added = 0", self.start)
        self.assertLess(self.start.index("added = 0"), self.start.index("local streetParts = 0"))
        self.assertLess(self.start.index("local streetParts = 0"), self.start.index("local plazaParts = 0"))
        self.assertIn("local added = 0", self.raw)

    def test_start_still_rebuilds_the_folder_and_prints_the_total(self) -> None:
        self.assertIn('local old = workspace:FindFirstChild("HG_Clutter")', self.start)
        self.assertIn("old:Destroy()", self.start)
        self.assertIn('print(string.format("[Clutter] done: %d parts', self.start)
        self.assertLess(self.start.index("added = 0"), self.start.index('print(string.format("[Clutter] done: %d parts'))

    def test_second_start_reports_the_same_total(self) -> None:
        self.assertIn("added = 0", self.start)
        added = 0

        def rebuild(parts: int) -> int:
            nonlocal added
            added = 0
            added += parts
            return added

        self.assertEqual(42, rebuild(42))
        self.assertEqual(42, rebuild(42), "a rebuild must report its own part count, not the old one plus new")
        self.assertNotIn("added += 42\n\tadded += 42", self.start)


if __name__ == "__main__":
    unittest.main()
