"""Pass 108: the card readability proof is a real render, so the test runs the renderer and reads pixels."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

try:
    import render_card  # noqa: E402
except ImportError:  # Pillow is the only import here that a bare machine can lack
    render_card = None


class CardRender(unittest.TestCase):
    def setUp(self) -> None:
        if render_card is None:
            self.skipTest("Pillow is not installed: pip install Pillow, or run bash scripts/setup_host.sh")

    def test_320_px_text_is_at_least_nine_pixels(self) -> None:
        row = render_card.render(320)
        for key in ("name", "pill", "line"):
            self.assertGreaterEqual(row[key], 9, f"{key} ink is {row[key]} px at 320, under the 9 px floor")

    def test_png_exists_and_is_small(self) -> None:
        render_card.main()
        png = ROOT / "projects" / "hidden-gems-beta" / "captures" / "p107" / "card-320.png"
        self.assertTrue(png.exists(), "card-320.png must exist")
        self.assertLess(png.stat().st_size, 60 * 1024, "card-320.png must stay under 60 KB")

    def test_readability_file_has_all_three_widths(self) -> None:
        render_card.main()
        text = (ROOT / "projects" / "hidden-gems-beta" / "captures" / "p107" / "card-readability.txt").read_text(encoding="utf-8")
        for width in ("320 px", "480 px", "960 px"):
            self.assertIn(width, text)


if __name__ == "__main__":
    unittest.main()
