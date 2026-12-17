"""World pass 1 round 13: WorldMotion forge glow stops burning at 3+ brightness and range 42."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "WorldMotion.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "WorldMotion.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class WorldMotionForgeLightTest(unittest.TestCase):
    def test_forge_light_is_capped(self) -> None:
        src = read(BETA)
        self.assertIn("light.Range = 30", src)
        self.assertIn("light.Brightness = 1.15", src)
        self.assertIn(
            "forgeLight.Brightness = if d < 220 then 1.05 + math.sin(clock * 2.2) * 0.18 + math.sin(clock * 5.7) * 0.06 else 0",
            src,
        )
        self.assertNotIn("light.Range = 42", src)
        self.assertNotIn("light.Brightness = 3", src)
        self.assertNotIn("2.4 + math.sin(clock * 2.2) * 0.9", src)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
