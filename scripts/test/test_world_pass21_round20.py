"""World pass 21 round 20: RusticLook.clearPlace guards x, z, top and size."""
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
            body = s[s.index("local function clearPlace(x, z, top, size)"):s.index("local function windlass(x, z, top, parent)")]
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number" or (top ~= nil and type(top) ~= "number") or (size ~= nil and typeof(size) ~= "Vector3")', body, str(p))
            self.assertIn('return nil', body, str(p))
            self.assertLess(body.index('typeof(size) ~= "Vector3"'), body.index('local y = groundAt(x, z, top or 60)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
