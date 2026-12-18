"""World pass 10 round 19: WorldPaint and RusticLook restore the dimmed window glass palette.

Fresh fault: Light pass 2 round 8 dimmed window, pane and glass parts from 132,168,156 (luma 0.63,
above the 0.60 world-part cap) to 112,142,132 (luma 0.53) in WorldPaint and RusticLook, but main
had the bright glass back, so every town window was a hot pane again.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAIRS = [
    (ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "WorldPaint.luau",
     ROOT / "projects" / "hidden-gems" / "Server" / "WorldPaint.luau"),
    (ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau",
     ROOT / "projects" / "hidden-gems" / "Server" / "RusticLook.luau"),
]


class T(unittest.TestCase):
    def test_glass_is_dimmed_in_both_copies(self):
        for b, m in PAIRS:
            for p in (b, m):
                s = p.read_text(encoding="utf-8")
                self.assertIn("return Color3.fromRGB(112, 142, 132), M.Glass", s, str(p))
                self.assertNotIn("132, 168, 156", s, str(p))
            self.assertEqual(b.read_text(encoding="utf-8"), m.read_text(encoding="utf-8"))
        paint = PAIRS[0][0].read_text(encoding="utf-8")
        pal = paint[paint.index("local PALETTE_LIST = {"):paint.index("local function inCharacter(")]
        self.assertIn("Color3.fromRGB(112, 142, 132)", pal)


if __name__ == "__main__":
    unittest.main()
