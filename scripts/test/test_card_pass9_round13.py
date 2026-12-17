"""Pass 9 round 13: blank family or role on the tap page facts line falls back to a question mark."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round13(unittest.TestCase):
    def test_facts_blank_family_role(self) -> None:
        body = src()
        pinned = (
            '\tlocal familyText = type(g.family) == "string" and string.gsub(g.family, "%c+", " ") or ""\n'
            '\tlocal roleText = type(g.role) == "string" and string.gsub(g.role, "%c+", " ") or ""\n'
            '\tlocal rarityLabel = RANK[rarityKey] and rarityKey or "Rough"\n'
            '\tfacts.Text = string.format("%s gem   -   %s trade   -   %s", familyText, roleText, rarityLabel)'
        )
        self.assertIn(pinned, body)
        clean = (
            '\tif not string.find(familyText, "%S") then\n'
            '\t\tfamilyText = "?"\n'
            '\tend\n'
            '\tif not string.find(roleText, "%S") then\n'
            '\t\troleText = "?"\n'
            '\tend\n'
            '\tif familyText == "?" or roleText == "?" then\n'
            '\t\tfacts.Text = string.format("%s gem   -   %s trade   -   %s", familyText, roleText, rarityLabel)\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index(pinned), body.index(clean))
        self.assertLess(body.index(clean), body.index('local bondTrack = frame(page, "Bond track"'))
        self.assertEqual(body.count('string.find(familyText, "%S")'), 1)
        self.assertEqual(body.count('string.find(roleText, "%S")'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
