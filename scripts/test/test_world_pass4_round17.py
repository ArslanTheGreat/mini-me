"""World pass 4 round 17: RusticLook brazier light must sit below the old 1.25 glare."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "RusticLook.luau"


class RusticBrazierLightTest(unittest.TestCase):
    def test_both_copies_lower_brazier_brightness(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            start = src.index("local function brazierAt(")
            block = src[start:src.index("local function", start + 20)]
            self.assertTrue("light.Brightness = 1.15" in block, f"{label} brazier brightness 1.15")
            self.assertTrue("light.Brightness = 1.25" not in block, f"{label} brazier 1.25 remains")
            self.assertTrue("light.Range = 22" in block, f"{label} brazier range stays")
            self.assertTrue("light.Shadows = false" in block, f"{label} brazier shadows off")
            self.assertTrue("flicker(fire, light, 1.15, 1.7," in block, f"{label} brazier flicker base 1.15")

    def test_brazier_fire_and_rate_stay(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            self.assertTrue('part("Brazier fire"' in src, f"{label} brazier fire stays")
            self.assertTrue("stats.braziers += 1" in src, f"{label} brazier count stays")


if __name__ == "__main__":
    unittest.main()
