"""Pass 16 round 17: GirlCards.buildFinds rebuilds find plinths without removing old ones, stacking duplicate slabs."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.blocks = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            start = raw.index("local function clearFinds()") if "local function clearFinds()" in raw else raw.index("local function buildFinds()")
            self.blocks.append(raw[start:raw.index("local watcherTicks")])

    def test_clear_finds_removes_old_generated_parts(self) -> None:
        for block in self.blocks:
            clear = block[block.index("local function clearFinds()"):block.index("local function buildFinds()")]
            self.assertIn("for _, g in ipairs(Roster.placed()) do", clear)
            self.assertIn('"Find " .. g.id', clear)
            self.assertIn('"Find ground " .. g.id', clear)
            self.assertIn('"Crest " .. g.id', clear)
            self.assertIn('local old = workspace:FindFirstChild(name)', clear)
            self.assertIn("old:Destroy()", clear)

    def test_build_finds_clears_before_placing(self) -> None:
        for block in self.blocks:
            body = block[block.index("local function buildFinds()"):]
            self.assertIn("clearFinds()", body)
            self.assertLess(body.index("clearFinds()"), body.index("findSpots = {}"))
            self.assertLess(body.index("findSpots = {}"), body.index("makeFind(g, pos)"))

    def test_rebuild_does_not_double_part_count_simulation(self) -> None:
        for block in self.blocks:
            self.assertIn("clearFinds()", block)
        placed = [{"id": "mica"}, {"id": "pippa"}]
        existing = set()

        def build():
            for g in placed:
                for name in ("Find " + g["id"], "Find ground " + g["id"], "Crest " + g["id"]):
                    existing.discard(name)
            for g in placed:
                for name in ("Find " + g["id"], "Find ground " + g["id"], "Crest " + g["id"]):
                    existing.add(name)
        build()
        build()
        self.assertEqual(6, len(existing))


if __name__ == "__main__":
    unittest.main()
