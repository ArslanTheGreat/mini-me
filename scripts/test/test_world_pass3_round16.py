"""World pass 3 round 16: VaultFix shaft spotlight must be below the glare band."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VaultFix.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VaultFix.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class VaultFixShaftLightTest(unittest.TestCase):
    def test_shaft_spot_brightness_is_softened(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            block = src[src.index("local sl = shaft:FindFirstChildOfClass(\"SpotLight\")"):src.index("print(\"[Fix] shaft of light")]
            self.assertIn("sl.Angle = 26", block, path)
            self.assertIn("sl.Brightness = 1.15", block, path)
            self.assertIn("sl.Range = 28", block, path)
            self.assertNotIn("sl.Brightness = 1.3", src, path)
            self.assertIn("spot 26 degrees, 1.15, range 28", src, path)

    def test_prop_lights_and_shaft_contract_stay(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("l.Brightness = 0.9", src, path)
            self.assertIn("l.Range = 14", src, path)
            self.assertIn("shaft.Size = Vector3.new(4.5, 26, 4.5)", src, path)
            self.assertIn("shaft.CFrame = CFrame.new(cx, floorY + 13, cz)", src, path)


if __name__ == "__main__":
    unittest.main()
