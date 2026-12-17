"""Pass 6 round 16: the billboard redraw signature covers family, role, crest, style, ability, level and colours."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass6Round16(unittest.TestCase):
    def test_billboard_sig_extra_fields(self) -> None:
        body = src()
        clean = (
            '\t\t\tsig = sig .. "|" .. tostring(girl.family or "") .. "|" .. tostring(girl.role or "")\n'
            '\t\t\t\t.. "|" .. tostring(girl.crest or "") .. "|" .. tostring(girl.style or "")\n'
            '\t\t\t\t.. "|" .. tostring(girl.ability or "") .. "|" .. tostring(girl.level or "")\n'
            '\t\t\t\t.. "|" .. tostring(girl.familyColour) .. "|" .. tostring(girl.clothColour)\n'
            '\t\t\t\t.. "|" .. tostring(girl.trimColour) .. "|" .. tostring(girl.skinColour)\n'
            '\t\t\t\t.. "|" .. tostring(girl.hairColour) .. "|" .. tostring(girl.eyeColour)'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('tostring(CardArt.artId(girl))'), body.index(clean))
        self.assertLess(body.index(clean), body.index("if sig ~= c.sig then"))
        self.assertEqual(body.count("CardArt.draw(holder"), 1)
        self.assertEqual(body.count("sig = sig .."), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
