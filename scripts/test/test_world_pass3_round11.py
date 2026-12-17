"""World pass 3 round 11: forge glow brightness must sit below the glare band."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "WorldMotion.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "WorldMotion.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class ForgeGlowTest(unittest.TestCase):
    def test_forge_glow_brightness_is_softened(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index('light.Name = "ForgeGlow"')
            block = src[start:start + 260]
            self.assertIn("light.Range = 30", block, path)
            self.assertIn("light.Brightness = 1.15", block, path)
            self.assertIn("light.Color = Color3.fromRGB(255, 146, 62)", block, path)
            self.assertIn("light.Shadows = false", block, path)
            self.assertNotIn("light.Brightness = 1.3", block, path)

    def test_lanterns_are_unchanged(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn('if n == "Lantern" or n:find("Window light") or n:find("WindowLight") then', src, path)


if __name__ == "__main__":
    unittest.main()
