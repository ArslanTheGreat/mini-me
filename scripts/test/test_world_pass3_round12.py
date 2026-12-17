"""World pass 3 round 12: travel door lintel lamp brightness must be softened."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TravelDoorLampTest(unittest.TestCase):
    def test_door_lamp_brightness_is_softened(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index('local lamp = gem:FindFirstChild("PointLight")')
            block = src[start:start + 520]
            self.assertIn("lamp.Brightness = 1.15", block, path)
            self.assertIn("lamp.Range = 20", block, path)
            self.assertIn("lamp.Color = Cfg.code.gem", block, path)
            self.assertIn("lamp.Shadows = false", block, path)
            self.assertNotIn("lamp.Brightness = 1.4", src, path)

    def test_door_gem_and_prompt_contract_stay(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("gem.CanCollide = false", src, path)
            self.assertIn("gem.CanTouch = false", src, path)
            self.assertIn('prompt.Name = "TravelPrompt"', src, path)


if __name__ == "__main__":
    unittest.main()
