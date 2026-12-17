"""Pass 3 round 18: control characters in a card name are turned into spaces before measuring and drawing."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass3Round18(unittest.TestCase):
    def test_display_name_sanitized(self) -> None:
        body = src()
        pinned = 'local displayName = type(g.name) == "string" and g.name or tostring(g.name or "")'
        clean = 'displayName = string.gsub(displayName, "%c+", " ")'
        self.assertIn(pinned, body)
        self.assertIn(clean, body)
        self.assertLess(body.index(pinned), body.index(clean))
        tail = body[body.index(clean):]
        self.assertLess(tail.index(clean), tail.index("getNameSize(displayName)"))
        self.assertLess(tail.index(clean), tail.index("line(root, \"Name\""))
        self.assertEqual(body.count("string.gsub(displayName"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
