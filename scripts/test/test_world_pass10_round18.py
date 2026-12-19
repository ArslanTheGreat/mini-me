"""World pass 10 round 18: MoodLight.words rejects a non-string name before string.gsub.

Fresh fault: words(name) did string.gsub(name or "", ...), so a number or table name from a
caller errored the allowlist check and broke the whole mood scan.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MoodLight.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "MoodLight.luau"


class T(unittest.TestCase):
    def test_words_requires_string(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            fn = s[s.index("function MoodLight.words(name: string)"):s.index("local function matches(")]
            self.assertIn('local text = if type(name) == "string" then name else ""', fn, str(p))
            self.assertNotIn('name or ""', fn, str(p))
            self.assertLess(fn.index('if type(name) == "string" then name else ""'), fn.index("string.gsub(text"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
