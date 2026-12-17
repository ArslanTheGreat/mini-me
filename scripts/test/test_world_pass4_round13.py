"""World pass 4 round 13: BETA Guidance legacyKind must detect string-keyed cores."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
FALLBACK = '''\t-- Pass 5 round 17: a save round trip can turn core keys into strings, where #cores is 0.
\tif type(profile.cores) == "table" then
\t\tfor _ in pairs(profile.cores) do
\t\t\treturn "took"
\t\tend
\tend'''


class GuidanceLegacyCoresTest(unittest.TestCase):
    def test_beta_legacy_kind_has_pairs_fallback(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        start = src.index("local function legacyKind(profile: any): string?")
        block = src[start:src.index("local function migrate", start)]
        self.assertTrue(FALLBACK in block, "beta legacyKind needs string-keyed cores fallback")
        self.assertLess(block.index("for _ in pairs(profile.cores) do"), block.index("local wallet ="), "fallback must precede wallet check")

    def test_map_keeps_same_fallback(self) -> None:
        src = MAP.read_text(encoding="utf-8")
        start = src.index("local function legacyKind(profile: any): string?")
        block = src[start:src.index("local function migrate", start)]
        self.assertTrue(FALLBACK in block, "map legacyKind fallback stays")
        self.assertTrue("if (tonumber(profile.pick) or 1) > 1 then" in block, "pick evidence stays")


if __name__ == "__main__":
    unittest.main()
