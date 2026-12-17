"""World pass 4 round 16: BETA Guidance must not accept non-finite BETA_Pick as bought."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
GUARD = "if pick == pick and pick ~= math.huge and pick ~= -math.huge then"


class GuidancePickFiniteTest(unittest.TestCase):
    def test_beta_pick_guard_checks_finite_before_bought(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            start = src.index('local pick = player:GetAttribute("BETA_Pick")')
            block = src[start:]
            self.assertTrue('if type(pick) == "number" and pick >= 2 then' in block, f"{label} numeric pick guard stays")
            self.assertTrue(GUARD in block, f"{label} needs finite pick guard")
            self.assertLess(block.index(GUARD), block.index("s.bought = true"), f"{label} finite guard must precede bought")
            self.assertTrue("Pass 20 round 15" in block, f"{label} pass comment stays")

    def test_bought_step_and_stash_stay(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            self.assertTrue('boughtStep.key == "buy_pick"' in src, f"{label} buy step check stays")
            self.assertTrue("stash(player, s, true)" in src, f"{label} stash stays")


if __name__ == "__main__":
    unittest.main()
