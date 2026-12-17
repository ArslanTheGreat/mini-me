"""World pass 3 round 14: the map-only Ride hover gem light must be below the glare band."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RIDE = ROOT / "projects" / "hidden-gems" / "Server" / "Ride.luau"
TEST_FILE = Path(__file__)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class RideGlowTest(unittest.TestCase):
    def test_hover_ride_gem_light_brightness_is_softened(self) -> None:
        src = read(RIDE)
        block = src[src.index('light.Name = "RideLight"'):src.index("light.Parent = gem")]
        self.assertIn("light.Color = WARM", block)
        self.assertIn("light.Range = 8", block)
        self.assertIn("light.Brightness = 1.15", block)
        self.assertIn("light.Shadows = false", block)
        self.assertNotIn("light.Brightness = 1.4", src)

    def test_reli_bike_light_and_models_stay(self) -> None:
        src = read(RIDE)
        bike = src[src.index('if fancy then\n\t\tlocal gem = part(model, "Gem"'):]
        self.assertIn("light.Brightness = 1.1", bike)
        self.assertIn("light.Range = 12", bike)
        self.assertIn('model.Name = "BETA_Ride"', src)
        self.assertIn("light.Parent = gem", src)


if __name__ == "__main__":
    unittest.main()
