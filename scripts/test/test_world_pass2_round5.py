"""World pass 2 round 5: QualityClient panelWidth must reject non-finite viewport width."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "QualityClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "QualityClient.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class QualityPanelWidthGuardTest(unittest.TestCase):
    def test_panel_width_uses_finite_viewport_width(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function panelWidth(): number")
            end = src.index("\nend", start) + 4
            block = src[start:end]
            self.assertIn("local function finiteNumber(", src, path)
            self.assertIn("finiteNumber(camera and camera.ViewportSize.X, 1280)", block, path)
            self.assertIn("math.min(320, math.max(240, screen - 24))", block, path)

    def test_both_copies_match_for_the_guard(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
