"""MoodLight.tone rejects non-finite Color3 channels.

Fresh fault: tone computed luma and scale from raw channels, so a NaN or infinite channel returned a broken Color3 instead of a safe black.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/MoodLight.luau'
M = ROOT / 'projects/hidden-gems/Server/MoodLight.luau'


class T(unittest.TestCase):
    def test_tone_requires_finite_channels(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function MoodLight.tone('):s.index('-- Caps one light')]
            self.assertIn('\tif c.R ~= c.R or c.G ~= c.G or c.B ~= c.B or math.abs(c.R) == math.huge or math.abs(c.G) == math.huge or math.abs(c.B) == math.huge then\n\t\treturn Color3.new(0, 0, 0)\n\tend', block, str(p))
            self.assertLess(block.index('\tif typeof(c) ~= "Color3" then'), block.index('\tif c.R ~= c.R'), str(p))
            self.assertLess(block.index('\t\treturn Color3.new(0, 0, 0)\n\tend'), block.index('\tlocal l = luma(c)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
