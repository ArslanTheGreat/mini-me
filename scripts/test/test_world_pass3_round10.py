"""World pass 3 round 10: UndergroundLight BETA must restore surface Atmosphere values."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UndergroundLight.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "UndergroundLight.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class UndergroundLightAtmosphereTest(unittest.TestCase):
    def test_surface_atmosphere_density_haze_and_colour_are_saved(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function readSurface()")
            end = src.index("\nend", start) + 4
            block = src[start:end]
            self.assertIn('atmosDensity = (function() local a = Lighting:FindFirstChildOfClass("Atmosphere") return a and a.Density or nil end)()', block, path)
            self.assertIn('atmosHaze = (function() local a = Lighting:FindFirstChildOfClass("Atmosphere") return a and a.Haze or nil end)()', block, path)
            self.assertIn('atmosColor = (function() local a = Lighting:FindFirstChildOfClass("Atmosphere") return a and a.Color or nil end)()', block, path)

    def test_leaving_cave_restores_saved_surface_atmosphere(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("Density = if preset then preset.atmosDensity elseif type(surface.atmosDensity) == \"number\" then surface.atmosDensity else atmos.Density", src, path)
            self.assertIn("Haze = if preset then preset.atmosHaze elseif type(surface.atmosHaze) == \"number\" then surface.atmosHaze else atmos.Haze", src, path)
            self.assertIn("Color = if preset then CaveLight.colour(preset.atmosColour) else (surface.atmosColor or atmos.Color)", src, path)


if __name__ == "__main__":
    unittest.main()
