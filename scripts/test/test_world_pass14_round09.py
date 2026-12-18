"""HudClient.placeStrip guards non-table resources.

Fresh fault: placeStrip handed p.resources straight to H.pinLeft, so a panel with a missing or malformed resources field errored the layout bind.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/HudClient.luau'
M = ROOT / 'projects/hidden-gems/Client/HudClient.luau'


class T(unittest.TestCase):
    def test_place_strip_guards_resources(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function placeStrip('):s.index('H.bind(bar,placeStrip)')]
            self.assertIn('\tif type(p.resources) ~= "table" then\n\t\tp.resources = {}\n\tend\n\tH.pinLeft(strip,p.resources)', block, str(p))
            self.assertLess(block.index('\tif type(p.resources) ~= "table" then'), block.index('\tH.pinLeft(strip,p.resources)'), str(p))
            self.assertLess(block.index('H.pinLeft(strip,p.resources)'), block.index('refresh()'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
