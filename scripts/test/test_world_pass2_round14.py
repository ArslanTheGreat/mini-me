"""World pass 2 round 14: Great Tree lookout lantern glare must be toned down."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GreatTreeRoute.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "GreatTreeRoute.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class GreatTreeLanternGlareTest(unittest.TestCase):
    def test_lookout_lantern_light_is_toned(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index('local lantern = part("Lookout lantern"')
            end = src.index("light.Parent = lantern", start) + len("light.Parent = lantern")
            block = src[start:end]
            self.assertIn("light.Brightness = 1.15", block, path)
            self.assertIn("light.Range = 18", block, path)
            self.assertNotIn("light.Brightness = 1.6", block, path)
            self.assertNotIn("light.Range = 22", block, path)

    def test_both_copies_match_for_the_fix(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
