"""Pass 19 round 6: ToolUse bandage trusts NaN or infinite Health and MaxHealth."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolUse.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "ToolUse.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_bandage_checks_finite_health_and_max_health(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("bandage = function(player, _tool)"):source.index("\tpickaxe = function(player, _tool)")]
            self.assertIn("local health = tonumber(hum.Health)", block)
            self.assertIn("health == nil or health ~= health or health == math.huge or health == -math.huge", block)
            self.assertIn("if hum.Health <= 0 then", block)
            self.assertIn("local maxHealth = tonumber(hum.MaxHealth)", block)
            self.assertIn("maxHealth = 100", block)
            self.assertIn("hum.MaxHealth = maxHealth", block)
            self.assertIn("hum.Health = math.min(hum.MaxHealth, hum.Health + 25)", block)
            self.assertLess(block.index("local health = tonumber(hum.Health)"), block.index("if hum.Health <= 0 then"))
            self.assertLess(block.index("hum.MaxHealth = maxHealth"), block.index("hum.Health = math.min(hum.MaxHealth, hum.Health + 25)"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
