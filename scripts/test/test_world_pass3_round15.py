"""World pass 3 round 15: VaultDress seam and fill-gap lights must be below the glare band."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VaultDress.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VaultDress.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class VaultDressLightsTest(unittest.TestCase):
    def test_seam_and_fill_gap_lights_are_softened(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            seam = src[src.index('local ll = Instance.new("PointLight")'):src.index("local fill = Instance.new(\"PointLight\")")]
            self.assertIn("ll.Brightness = 1.15", seam, path)
            self.assertIn("ll.Range = 16", seam, path)
            gap_start = src.index('local l = Instance.new("PointLight")')
            gap = src[gap_start:src.index("l.Parent = d", gap_start)]
            self.assertIn("l.Brightness = 1.15", gap, path)
            self.assertIn("l.Range = 20", gap, path)
            self.assertNotIn("Brightness = 1.3", src, path)

    def test_fill_and_shelf_lights_stay(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("fill.Brightness = 1.1", src, path)
            self.assertIn("fill.Range = 28", src, path)
            self.assertIn("sl.Brightness = 0.9", src, path)
            self.assertIn("sl.Range = 28", src, path)


if __name__ == "__main__":
    unittest.main()
