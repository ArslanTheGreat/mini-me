"""Pass 8 round 18: GuidanceHud.setBeam skips the string sentinel key, not its string value."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GuidanceHud.luau"


class MapPass8Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.beam = self.raw[self.raw.index("local function setBeam(name: string)"):self.raw.index("RunService.RenderStepped:Connect")]

    def test_sentinel_is_skipped_by_key(self) -> None:
        self.assertIn('if part ~= "name" and part.Parent then', self.beam)
        self.assertNotIn('if home ~= "name" and part.Parent then', self.beam)

    def test_real_beam_parts_restore_size_and_transparency(self) -> None:
        self.assertIn("part.Transparency = home.transparency", self.beam)
        self.assertIn("part.Size = home.size", self.beam)
        self.assertIn('beamHome = { name = name }', self.beam)
        self.assertIn('beamHome[p] = { transparency = p.Transparency, size = p.Size }', self.beam)

    def test_same_beam_early_return_unchanged(self) -> None:
        self.assertIn("if next(beamParts) and beamHome.name == name then", self.beam)
        self.assertIn('if name == "" then', self.beam)
        self.assertIn('beamFor(name == "mine" and "Beam mine" or "Beam well")', self.beam)


if __name__ == "__main__":
    unittest.main()
