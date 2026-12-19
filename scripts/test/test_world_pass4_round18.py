"""World pass 4 round 18: RusticLook hanging lantern light must sit at 1.15."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "RusticLook.luau"


class RusticHangingLanternTest(unittest.TestCase):
    def test_both_copies_lower_hanging_lantern_brightness(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            start = src.index('local pane = part("Hanging lantern"')
            block = src[start:src.index("stats.props += 1", start)]
            self.assertTrue("light.Brightness = 1.15" in block, f"{label} hanging brightness 1.15")
            self.assertTrue("light.Brightness = 1.2" not in block, f"{label} hanging 1.2 remains")
            self.assertTrue("light.Range = 12" in block, f"{label} hanging range stays")
            self.assertTrue("light.Shadows = false" in block, f"{label} hanging shadows off")
            self.assertTrue("flicker(pane, light, 1.15, 2.3, i)" in block, f"{label} hanging flicker base 1.15")

    def test_hanging_lantern_geometry_and_count_stay(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            self.assertTrue('part("Hanging lantern", CFrame.new(px, y + 5.14, z), Vector3.new(0.6, 0.8, 0.6)' in src, f"{label} hanging geometry stays")
            self.assertTrue("stats.lanterns += 1" in src, f"{label} lantern count stays")


if __name__ == "__main__":
    unittest.main()
