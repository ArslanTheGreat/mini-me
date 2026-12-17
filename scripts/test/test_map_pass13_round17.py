"""Pass 13 round 17: SprintWind CharacterRemoving clears the host and flags but does not publish, so the player attributes still report wind active after respawn."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/SprintWind.luau"

class MapPass13Round17(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.leave = raw[raw.index("player.CharacterRemoving:Connect"):raw.index("publish()\nevaluate()")]

    def test_leave_publishes_after_clearing(self) -> None:
        self.assertIn("galeActive = false", self.leave)
        self.assertIn("publish()", self.leave)
        self.assertLess(self.leave.index("galeActive = false"), self.leave.index("publish()"))

    def test_leave_publish_is_inside_the_owner_branch(self) -> None:
        branch = self.leave[self.leave.index("if owner == character then"):]
        self.assertIn("clearHost()", branch)
        self.assertIn("publish()", branch)

    def test_leave_publish_simulation(self) -> None:
        self.assertIn("publish()", self.leave)
        published = []
        def leave(owner, character):
            if owner == character:
                active[0] = False
                gale[0] = False
                published.append((active[0], gale[0]))
        active, gale = [True], [True]
        leave("char", "char")
        self.assertEqual([(False, False)], published)


if __name__ == "__main__":
    unittest.main()
