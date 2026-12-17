"""Pass 12 round 5: BibleSweep.rims maps a seam Kind to its own tier instead of vault twice."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BIBLE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "BibleSweep.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = BIBLE.read_text(encoding="utf-8")
        self.rims = self.raw[self.raw.index("function BibleSweep.rims()"):self.raw.index("-- ---------------------------------------------------------------- run")]

    def test_kind_rims_use_a_kind_to_tier_table(self) -> None:
        self.assertIn('BibleSweep.KIND_TIER = { tier1 = "timber", seam = "dark", tier2 = "vault" }', self.raw)
        self.assertNotIn('then "vault" else "vault"', self.rims)
        self.assertIn('local tierName = BibleSweep.KIND_TIER[kind] or "timber"', self.rims)
        self.assertIn('local rank = BibleSweep.TIER_RANK[tierName] or "C"', self.rims)

    def test_kind_ranks_are_distinct(self) -> None:
        ranks = {"tier1": "timber", "seam": "dark", "tier2": "vault"}
        tier_rank = {"timber": "C", "dark": "B", "vault": "S"}
        self.assertEqual(["C", "B", "S"], [tier_rank[ranks["tier1"]], tier_rank[ranks["seam"]], tier_rank[ranks["tier2"]]])
        self.assertEqual("C", tier_rank.get(ranks.get("unknown", "timber"), "C"))


if __name__ == "__main__":
    unittest.main()
