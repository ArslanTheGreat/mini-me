"""Pass 6 round 5: the shared text helpers turn non-string and non-finite values into safe text."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass6Round05(unittest.TestCase):
    def test_safe_text_helper(self) -> None:
        body = src()
        helper = (
            'local function safeText(value)\n'
            '\tif type(value) == "string" then\n'
            '\t\treturn value\n'
            '\tend\n'
            '\tif type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge then\n'
            '\t\treturn tostring(value)\n'
            '\tend\n'
            '\treturn ""\n'
            'end'
        )
        self.assertIn(helper, body)
        self.assertLess(body.index("local function safeText(value)"), body.index("local function text(parent"))
        self.assertEqual(body.count("t.Text = safeText(value)"), 2)
        self.assertEqual(body.count("t.Text = value"), 0)
        self.assertIn("t.Text = safeText(value)\n\tt.ZIndex = 5", body)
        self.assertIn("t.Text = safeText(value)\n\tt.Parent = parent", body)
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
