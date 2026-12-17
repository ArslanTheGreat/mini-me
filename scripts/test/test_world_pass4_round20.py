"""World pass 4 round 20: VillageCavern crest light must sit at 1.15 in both copies."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"


class CavernCrestLightTest(unittest.TestCase):
    def test_both_copies_lower_crest_light(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            start = src.index("local crestLight = Instance.new(")
            block = src[start:start + 400]
            self.assertTrue("crestLight.Brightness = 1.15" in block, f"{label} crest light 1.15")
            self.assertTrue("crestLight.Brightness = 1.2" not in block, f"{label} crest light 1.2 remains")
            self.assertTrue("crestLight.Range = 28" in block, f"{label} crest range stays")
            self.assertTrue("crestLight.Color = Color3.fromRGB(185, 148, 90)" in block, f"{label} crest colour stays")
            self.assertTrue("crestLight.Shadows = false" in block, f"{label} crest shadows off")

    def test_crest_and_glow_contract_stay(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            self.assertTrue('local crest = part(mouth, "Crest"' in src, f"{label} crest mesh stays")
            self.assertTrue("crestLight.Parent = crest" in src, f"{label} crest parent stays")
            self.assertTrue("glowBrightness = 1.5" in src, f"{label} pinned glow tier stays")


if __name__ == "__main__":
    unittest.main()
