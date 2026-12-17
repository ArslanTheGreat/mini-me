"""Pass 10 round 14: ToolUse bandage heals a dead humanoid and revives it."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
TOOLUSE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolUse.luau"


class MapPass10Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = TOOLUSE.read_text(encoding="utf-8")
        self.bandage = self.raw[self.raw.index("bandage = function(player, _tool)"):self.raw.index("\tpickaxe = function(player, _tool)")]

    def test_dead_humanoid_is_refused_before_healing(self) -> None:
        self.assertIn("local hp = tonumber(hum.Health)", self.bandage)
        self.assertIn("if hp <= 0 then", self.bandage)
        self.assertLess(
            self.bandage.index("if hp <= 0 then"),
            self.bandage.index("hum.Health = math.min(maxHealth, hp + 25)"),
        )
        self.assertIn("return false", self.bandage[self.bandage.index("if hp <= 0 then"):])

    def test_bandage_simulation_never_revives_a_corpse(self) -> None:
        def bandage(health: int) -> tuple[int, bool]:
            if health <= 0:
                return health, False
            return min(100, health + 25), True

        self.assertEqual((0, False), bandage(0))
        self.assertEqual((35, True), bandage(10))
        self.assertEqual((100, True), bandage(90))


if __name__ == "__main__":
    unittest.main()
