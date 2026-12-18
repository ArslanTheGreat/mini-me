"""World pass 17 round 8: RusticLook.flickerStart skips a non-Instance stored light."""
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
            body = s[s.index("function Look.flickerStart()"):s.index("local function lanternAt")]
            self.assertIn('if type(l) ~= "table" or typeof(l.light) ~= "Instance" or not l.light.Parent then', body, str(p))
            self.assertNotIn('or not l.light or not l.light.Parent', body, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
