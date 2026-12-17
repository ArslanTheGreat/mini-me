"""World pass 4 round 1: map Top HG_TravelDoors lamp must be below the glare band."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOP = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "HG_TravelDoors.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TopTravelDoorLampTest(unittest.TestCase):
    def test_map_top_door_lamp_brightness_is_softened(self) -> None:
        src = read(TOP)
        start = src.index('local lamp = Instance.new("PointLight")')
        block = src[start:src.index("lamp.Parent = gem", start)]
        self.assertIn("lamp.Brightness = 1.15", block)
        self.assertIn("lamp.Range = 20", block)
        self.assertIn("lamp.Color = Cfg.code.gem", block)
        self.assertIn("lamp.Shadows = false", block)
        self.assertNotIn("lamp.Brightness = 1.4", src)

    def test_top_gem_and_prompt_contract_stay(self) -> None:
        src = read(TOP)
        self.assertIn("gem.CanCollide = false", src)
        self.assertIn("gem.CanTouch = false", src)
        self.assertIn("The prompt hangs on it", src)


if __name__ == "__main__":
    unittest.main()
