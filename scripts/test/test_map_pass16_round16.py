"""Pass 16 round 16: GirlCards find plinth and ground are solid but not queryable, so rays and camera pass through them."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.finds = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            self.finds.append(raw[raw.index("local function makeFind("):raw.index("local watcherTicks")])

    def test_plinth_is_queryable_and_not_touching(self) -> None:
        for block in self.finds:
            plinth = block[block.index('plinth.Name = "Find " .. g.id'):block.index("-- Pass 79: the plinth needs ground")]
            self.assertIn("plinth.CanQuery = true", plinth)
            self.assertIn("plinth.CanTouch = false", plinth)
            self.assertIn("plinth.CanCollide = true", plinth)

    def test_ground_is_queryable_and_not_touching(self) -> None:
        for block in self.finds:
            ground = block[block.index('ground.Name = "Find ground " .. g.id'):block.index('gem.Name = "Crest "')]
            self.assertIn("ground.CanQuery = true", ground)
            self.assertIn("ground.CanTouch = false", ground)
            self.assertIn("ground.CanCollide = true", ground)

    def test_both_parts_are_no_longer_query_false(self) -> None:
        for block in self.finds:
            self.assertNotIn("plinth.CanQuery = false", block)
            self.assertNotIn("ground.CanQuery = false", block)
            self.assertIn("CanQuery = true", block)


if __name__ == "__main__":
    unittest.main()
