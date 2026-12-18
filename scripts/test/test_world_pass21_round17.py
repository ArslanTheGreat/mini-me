"""World pass 21 round 17: ToyPalette.has skips a non-string word."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/ToyPalette.luau'
M = ROOT / 'projects/hidden-gems/Server/ToyPalette.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function has(name: string, ...): boolean"):s.index("-- two tones, chosen on a 9-stud grid")]
            self.assertIn('if type(word) ~= "string" then', body, str(p))
            self.assertIn('continue', body, str(p))
            self.assertLess(body.index('type(word) ~= "string"'), body.index('low:find(word, 1, true)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
