"""World pass 12 round 10: TalkBox short and shortName clip by UTF-8 characters.

Fresh fault: short() and shortName() measured and cut with # and string.sub, so a line with
multi-byte letters could split a glyph and exceed the 46-letter or 18-letter limit.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TalkBox.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "TalkBox.luau"


class T(unittest.TestCase):
    def test_short_text_uses_utf8_length_and_offset(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function tooLong("):s.index("local function stopWalk()")]
            self.assertIn("local function tooLong(text, limit)", block, str(p))
            self.assertIn("local function clipChars(text, limit)", block, str(p))
            self.assertIn("utf8.len(text)", block, str(p))
            self.assertIn("utf8.offset(text, limit + 1)", block, str(p))
            self.assertIn("if tooLong(one, MAX_LINE) then", block, str(p))
            self.assertIn("local cut = clipChars(one, MAX_LINE - 1)", block, str(p))
            self.assertIn("if tooLong(one, MAX_NAME) then", block, str(p))
            self.assertIn('one = clipChars(one, MAX_NAME) .. "..."', block, str(p))
            self.assertNotIn("#one > MAX_LINE", block, str(p))
            self.assertNotIn("#one > MAX_NAME", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
