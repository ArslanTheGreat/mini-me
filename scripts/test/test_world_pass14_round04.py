"""FindGround.solidGroundAt guards non-table ignore list.

Fresh fault: solidGroundAt passed ignore straight to FilterDescendantsInstances, so a non-table ignore value broke the ground probe instead of scanning unfiltered.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/FindGround.luau'
M = ROOT / 'projects/hidden-gems/Server/FindGround.luau'


class T(unittest.TestCase):
    def test_ignore_list_is_table(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function solidGroundAt'):s.index('function Ground.start')]
            self.assertIn('\tif type(ignore) ~= "table" then\n\t\tignore = {}\n\tend\n\toverlapParams.FilterDescendantsInstances = ignore', block, str(p))
            self.assertLess(block.index('\tif type(ignore) ~= "table" then'), block.index('\toverlapParams.FilterDescendantsInstances = ignore'), str(p))
            self.assertNotIn('overlapParams.FilterDescendantsInstances = ignore or {}', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
