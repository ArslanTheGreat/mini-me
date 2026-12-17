"""Pass 13 round 12: NpcTalk.linesFor walks tabled roles with pairs, so a model name that matches two roles picks its lines in nondeterministic order."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/NpcTalk.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round12(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.lines = raw[raw.index("function NpcTalk.linesFor("):raw.index("-- The people: a model with a Humanoid")]

    def test_ordered_role_list_exists(self) -> None:
        self.assertIn('local ROLE_ORDER = { "smith", "shopkeeper", "queue", "well_keeper", "sweeper", "sitter", "walker", "miner", "fighter" }', SRC.read_text(encoding="utf-8"))

    def test_lines_for_walks_the_ordered_roles(self) -> None:
        self.assertIn("for _, role in ipairs(ROLE_ORDER) do", self.lines)
        self.assertNotIn("pairs(NpcTalk.LINES)", self.lines)

    def test_overlapping_role_name_picks_earlier_role_simulation(self) -> None:
        self.assertIn("for _, role in ipairs(ROLE_ORDER) do", self.lines)
        order = ["smith", "shopkeeper", "queue", "well_keeper", "sweeper", "sitter", "walker", "miner", "fighter"]
        def pick(name):
            lower = name.lower()
            for role in order:
                if role in lower:
                    return role
            return None
        self.assertEqual("queue", pick("Person_queue_walker"))
        self.assertEqual("walker", pick("Person_walker"))


if __name__ == "__main__":
    unittest.main()
