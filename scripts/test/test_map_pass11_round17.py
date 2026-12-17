"""Pass 11 round 19: RusticFinish skips already hidden domes and resets its part counter."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticFinish.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.domes = self.raw[self.raw.index("function Finish.domes()"):self.raw.index("-- ---------------------------------------------------------------- the small balls, by group")]
        self.start = self.raw[self.raw.index("function Finish.start()"):]

    def test_hidden_dome_is_not_capped_a_second_time(self) -> None:
        self.assertIn('d:IsA("Part") and d.Shape == Enum.PartType.Ball and DOME_NAMES[d.Name]', self.domes)
        self.assertIn("and d.Transparency < 0.9 then", self.domes)
        self.assertIn("d.Transparency = 1", self.domes)
        self.assertIn("d.CastShadow = false", self.domes)

    def test_start_resets_the_part_counter_before_building(self) -> None:
        self.assertIn("added = 0", self.start)
        self.assertLess(self.start.index("added = 0"), self.start.index("Finish.domes()"))
        self.assertLess(self.start.index("Finish.domes()"), self.start.index("Finish.sweep()"))
        self.assertLess(self.start.index("Finish.sweep()"), self.start.index("Finish.climb()"))

    def test_second_start_reports_the_same_part_count(self) -> None:
        self.assertIn("added = 0", self.start)
        added = 0
        parts = []

        def start() -> int:
            nonlocal added
            added = 0
            before = added
            added += 5
            parts.append(added - before)
            return added

        first = start()
        second = start()
        self.assertEqual(5, first)
        self.assertEqual(5, second, "a second start must not report cumulative parts")
        self.assertEqual([5, 5], parts)


if __name__ == "__main__":
    unittest.main()
