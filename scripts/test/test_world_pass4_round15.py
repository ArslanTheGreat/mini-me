"""World pass 4 round 15: BETA Guidance.tick must reject non-finite dust and pulls."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
DUST = 'if type(dust) == "number" and dust == dust and dust ~= math.huge and dust ~= -math.huge then'
PULLS = 'if type(pulls) == "number" and pulls == pulls and pulls ~= math.huge and pulls ~= -math.huge then'


class GuidanceTickFiniteTest(unittest.TestCase):
    def test_beta_tick_rejects_non_finite_dust_and_pulls(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        start = src.index("local function tick()")
        block = src[start:]
        self.assertTrue(DUST in block, "beta dust guard must be finite")
        self.assertTrue(PULLS in block, "beta pulls guard must be finite")
        self.assertTrue('if type(dust) == "number" then' not in block, "beta raw dust guard remains")
        self.assertTrue('if type(pulls) == "number" then' not in block, "beta raw pulls guard remains")

    def test_map_keeps_finite_guards_and_dust_accounting(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            self.assertTrue("s.earned += dust - s.lastDust" in src, f"{label} dust earning stays")
            self.assertTrue("s.lastDust = dust" in src, f"{label} lastDust update stays")
            self.assertTrue("s.pulls = pulls" in src, f"{label} pulls update stays")
        mp = MAP.read_text(encoding="utf-8")
        self.assertTrue(DUST in mp and PULLS in mp, "map finite guards stay")


if __name__ == "__main__":
    unittest.main()
