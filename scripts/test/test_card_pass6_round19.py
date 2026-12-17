"""Pass 6 round 19: abilityParts ignores a blank head before a colon."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass6Round19(unittest.TestCase):
    def test_ability_colon_head_guard(self) -> None:
        body = src()
        block = body[body.index("local function abilityParts(g)"):body.index("CardArt.abilityParts = abilityParts")]
        pinned = '\tlocal head, rest = string.match(full, "^([^:]+):%s*(.+)$")'
        clean = '\tif head and rest and string.find(head, "%S") then'
        self.assertIn(pinned, block)
        self.assertIn(clean, block)
        self.assertLess(block.index(pinned), block.index(clean))
        self.assertLess(block.index(clean), block.index('return full, ""'))
        self.assertEqual(body.count('string.find(head, "%S")'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
