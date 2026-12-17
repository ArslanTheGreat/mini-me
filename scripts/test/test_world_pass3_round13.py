"""World pass 3 round 13: Deep Well portal lights must be below the glare band."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "DeepWell.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class DeepWellPortalLightsTest(unittest.TestCase):
    def test_portal_face_and_beam_light_brightness_are_softened(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            face = src[src.index('faceLight.Name = "PortalGlow"'):src.index("faceLight.Parent = face")]
            self.assertIn("faceLight.Range = 30", face, path)
            self.assertIn("faceLight.Brightness = 1.25", face, path)
            self.assertIn("faceLight.Color = Color3.fromRGB(150, 110, 255)", face, path)
            beam = src[src.index("local beamLight = Instance.new(\"PointLight\")"):src.index("beamLight.Parent = beam")]
            self.assertIn("beamLight.Range = 40", beam, path)
            self.assertIn("beamLight.Brightness = 1.15", beam, path)
            self.assertIn("beamLight.Color = Color3.fromRGB(160, 120, 255)", beam, path)
            self.assertNotIn("faceLight.Brightness = 2.4", src, path)
            self.assertNotIn("beamLight.Brightness = 1.6", src, path)

    def test_portal_geometry_and_glass_beam_stay(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn('local face = part(model, "Portal face", Vector3.new(13, 13, 0.5)', src, path)
            self.assertIn('local beam = part(model, "Portal beam", Vector3.new(80, 9, 9)', src, path)
            self.assertIn("Transparency = 0.86, CanCollide = false", src, path)


if __name__ == "__main__":
    unittest.main()
