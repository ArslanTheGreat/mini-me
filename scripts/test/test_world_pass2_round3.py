"""World pass 2 round 3: Gemkin panel fitPanel must reject non-finite viewport height."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GemkinPanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GemkinPanel.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class GemkinFitPanelGuardTest(unittest.TestCase):
    def test_fit_panel_uses_finite_viewport_height(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function fitPanel()")
            end = src.index("\nend", start) + 4
            block = src[start:end]
            self.assertIn("local function finiteNumber(", src, path)
            self.assertIn("finiteNumber(camera and camera.ViewportSize.Y, 720)", block, path)
            self.assertIn("math.min(PANEL_H, math.max(220, vh - 16))", block, path)

    def test_both_copies_match_for_the_guard(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
