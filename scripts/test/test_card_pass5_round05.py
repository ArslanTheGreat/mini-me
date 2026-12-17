"""Pass 5 round 5: a non-string name shows empty on the card face, never a table address."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass5Round05(unittest.TestCase):
    def test_non_string_name_empty_on_face(self) -> None:
        body = src()
        pinned = '\tlocal displayName = type(g.name) == "string" and g.name or tostring(g.name or "")\n\tdisplayName = string.gsub(displayName, "%c+", " ")'
        clean = '\tif type(g.name) ~= "string" then\n\t\tdisplayName = ""\n\tend'
        self.assertIn(pinned, body)
        self.assertIn(pinned + "\n" + clean, body)
        self.assertLess(body.index(pinned + "\n" + clean), body.index('line(root, "Name"'))
        self.assertEqual(body.count("if type(g.name) ~= \"string\" then"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
