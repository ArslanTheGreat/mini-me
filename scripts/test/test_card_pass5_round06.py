"""Pass 5 round 6: the NOT MET zone label cleans control characters like the name line."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass5Round06(unittest.TestCase):
    def test_zone_name_control_cleanup(self) -> None:
        body = src()
        pinned = '\tlocal zoneName = type(g.zoneName) == "string" and g.zoneName or ""'
        clean = '\tzoneName = string.gsub(zoneName, "%c+", " ")'
        self.assertIn(pinned, body)
        self.assertIn(pinned + "\n" + clean, body)
        self.assertLess(body.index(pinned + "\n" + clean), body.index("local attackName, attackText = abilityParts(g)"))
        self.assertLess(body.index(clean), body.index('line(veil, "Where"'))
        self.assertEqual(body.count('string.gsub(zoneName'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
