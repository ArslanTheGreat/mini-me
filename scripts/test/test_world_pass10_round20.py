"""World pass 10 round 20: WorldMotion restores muted anchor, spray and smoke colours.

Fresh fault: Light pass 2 round 12 muted WorldMotion's invisible spray, sound and smoke anchor
parts from 255,255,255 (luma 1.00) to 70,78,86 and the Spray / Smoke emitters to 150,166,176 and
170,170,176, but main had the white anchors and bright emitters back, so water mist and chimney
smoke glowed white at the seams.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "WorldMotion.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "WorldMotion.luau"


class T(unittest.TestCase):
    def test_anchors_and_emitters_are_muted(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn("Color3.fromRGB(255, 255, 255)", s, str(p))
            self.assertGreaterEqual(s.count("Color3.fromRGB(70, 78, 86)"), 3, str(p))
            self.assertIn("emitter.Color = ColorSequence.new(Color3.fromRGB(150, 166, 176))", s, str(p))
            self.assertIn("emitter.Color = ColorSequence.new(Color3.fromRGB(170, 170, 176))", s, str(p))
            self.assertNotIn("Color3.fromRGB(214, 214, 220)", s, str(p))
            self.assertNotIn("emitter.Color = ColorSequence.new(Color3.fromRGB(160, 184, 196))", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
