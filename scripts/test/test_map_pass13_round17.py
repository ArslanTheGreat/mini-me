"""Pass 13 round 17: SprintWind CharacterRemoving clears the host and flags and publishes the off state.

Master made v794 movement the new baseline on 2026-12-17; later pass 17-23 movement file changes are
superseded. In v794 the leave handler called `clearHost()`, set `active = false` and `galeActive = false`
with no publish. Pass 25 round 15 (fix commit f3c774bd) adds `publish()` inside the owner branch so
HG_SprintWindActive and the part counts read 0 at once.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/SprintWind.luau"


class MapPass13Round17(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.leave = raw[raw.index("player.CharacterRemoving:Connect"):raw.index("publish()\nevaluate()")]

    def test_leave_clears_and_publishes(self) -> None:
        self.assertIn("galeActive = false", self.leave)
        self.assertIn("active = false", self.leave)
        self.assertIn("publish()", self.leave)

    def test_leave_clear_is_inside_the_owner_branch(self) -> None:
        branch = self.leave[self.leave.index("if owner == character then"):]
        self.assertIn("clearHost()", branch)
        self.assertIn("active = false", branch)
        self.assertIn("galeActive = false", branch)
        self.assertIn("publish()", branch)

    def test_leave_simulation(self) -> None:
        active, gale = [True], [True]

        def leave(owner, character):
            if owner == character:
                active[0] = False
                gale[0] = False

        leave("char", "char")
        leave("other", "char")
        self.assertEqual((False, False), (active[0], gale[0]))


if __name__ == "__main__":
    unittest.main()
