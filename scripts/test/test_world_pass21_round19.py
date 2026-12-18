"""World pass 21 round 19: RusticLook.freeAt rejects non-finite cf or size."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticLook.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticLook.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function freeAt(cf, size, tolerance)"):s.index("-- Prompt pads and doorway thresholds: decoration keeps 6 studs away from these.")]
            self.assertIn('cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z', body, str(p))
            self.assertIn('size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z', body, str(p))
            self.assertIn('return false, 0', body, str(p))
            self.assertLess(body.index('size.X ~= size.X'), body.index('local params = OverlapParams.new()'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
