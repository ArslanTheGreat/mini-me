"""Landing.flashFor guards player Instance.

Fresh fault: flashFor called player:SetAttribute without an Instance check, so a nil or malformed player errored the health flash instead of returning nil.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/shared/Landing.luau'
M = ROOT / 'projects/hidden-gems/Shared/Landing.luau'


class T(unittest.TestCase):
    def test_flash_for_guards_player_instance(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Landing.flashFor('):s.index('-- The one call the studio chat makes on the client')]
            self.assertIn('\tif typeof(player) ~= "Instance" then\n\t\treturn nil\n\tend\n\tlocal pulse = Landing.flash(before, after)', block, str(p))
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('local pulse = Landing.flash(before, after)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
