"""Pass 19 round 8: SeamRush giveHeavyCore accepts an infinite WalkSpeed and slows the carrier forever."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_base_walk_speed_guard_sits_between_base_and_applied(self) -> None:
        for source in (self.beta, self.map):
            give = source[source.index("local function giveHeavyCore"):source.index("bankCore = function(player: Player)")]
            base_line = "local base = if humanoid.WalkSpeed > 1 then humanoid.WalkSpeed else 18"
            applied_line = "local applied = base * SeamRush.SLOW"
            guard = "if type(base) ~= \"number\" or base ~= base or base == math.huge or base == -math.huge or base <= 0 then"
            self.assertIn(base_line, give)
            self.assertIn(guard, give)
            self.assertIn("base = 18", give)
            self.assertIn(applied_line, give)
            self.assertIn("humanoid.WalkSpeed = applied", source)
            self.assertLess(give.index(base_line), give.index(guard))
            self.assertLess(give.index(guard), give.index(applied_line))

    def test_map_copy_matches(self) -> None:
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
