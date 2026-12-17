"""World pass 1 round 4: GuidePanel.fit must not let a non-finite viewport poison its size."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GuidePanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GuidePanel.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class GuidePanelFiniteViewportTest(unittest.TestCase):
    def test_fit_uses_finite_viewport_numbers(self) -> None:
        src = read(BETA)
        self.assertIn("local function finiteNumber(value, fallback)", src)
        self.assertIn("value == value", src)
        start = src.index("local function fit()")
        end = src.index("local function ask(", start)
        block = src[start:end]
        self.assertIn("finiteNumber(viewport.X, 360)", block)
        self.assertIn("finiteNumber(viewport.Y, 640)", block)
        self.assertIn("finiteNumber(snipe.AbsoluteSize.X, 0)", block)
        self.assertIn("finiteNumber(snipe.AbsoluteSize.Y, 0)", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
