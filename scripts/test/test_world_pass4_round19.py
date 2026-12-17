"""World pass 4 round 19: DeepWell sign light must sit at 1.15 in both copies."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "DeepWell.luau"


class DeepWellSignLightTest(unittest.TestCase):
    def test_both_copies_lower_sign_light(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            start = src.index("local signLight = Instance.new(")
            block = src[start:src.index("signLight.Parent = board", start)]
            self.assertTrue("signLight.Brightness = 1.15" in block, f"{label} sign light 1.15")
            self.assertTrue("signLight.Brightness = 1.2" not in block, f"{label} sign light 1.2 remains")
            self.assertTrue("signLight.Range = 18" in block, f"{label} sign range stays")
            self.assertTrue("signLight.Color = Color3.fromRGB(255, 214, 150)" in block, f"{label} sign colour stays")
            self.assertTrue("signLight.Face = Enum.NormalId.Front" in block, f"{label} sign face stays")

    def test_deep_well_seam_light_and_board_stay(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            self.assertTrue("signLight.Parent = board" in src, f"{label} sign parent stays")
            self.assertTrue("faceLight.Brightness = 1.25" in src, f"{label} pinned seam face light stays")


if __name__ == "__main__":
    unittest.main()
