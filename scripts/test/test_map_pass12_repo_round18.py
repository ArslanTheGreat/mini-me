"""Pass 12 round 18: BibleSweep.valueSteps never steps a part that was already stepped."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "BibleSweep.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.steps = self.raw[
            self.raw.index("function BibleSweep.valueSteps"):self.raw.index("-- ---------------------------------------------------------------- 3. rims")
        ]

    def test_value_step_condition_skips_seen_a_and_seen_b(self) -> None:
        self.assertIn("if a.Color == b.Color and not seen[a] and not seen[b] and touching(a, b) then", self.steps)

    def test_stepped_part_is_not_flipped_back_by_a_later_neighbour(self) -> None:
        CREAM, STONE = "CREAM", "STONE"
        parts = [CREAM, STONE, CREAM]
        seen = [False, False, False]
        steps = {CREAM: STONE, STONE: CREAM}
        stepped = 0
        for i in range(len(parts)):
            for j in range(i + 1, len(parts)):
                if parts[i] == parts[j] and not seen[i] and not seen[j]:
                    seen[j] = True
                    if parts[j] in steps:
                        parts[j] = steps[parts[j]]
                        stepped += 1
        self.assertEqual(1, stepped)
        self.assertEqual(STONE, parts[2])


if __name__ == "__main__":
    unittest.main()
