"""Pass 15 round 12: SeamRush.openNow accepts an unknown forced tier and consumes FIRST_SPOT building it."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/SeamRush.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.open_now = self.raw[self.raw.index("function SeamRush.openNow(forcedTier: string?)"):self.raw.index("function SeamRush.report")]

    def test_tier_is_validated_before_free_spot(self) -> None:
        open_now = self.open_now
        self.assertIn("local tier = tierById(tierId)", open_now)
        self.assertIn("if not tier then", open_now)
        self.assertLess(open_now.index("if not tier then"), open_now.index("freeSpot(tierId)"))
        self.assertLess(open_now.index("local tier = tierById(tierId)"), open_now.index("freeSpot(tierId)"))

    def test_unknown_tier_refuses_before_building(self) -> None:
        open_now = self.open_now
        self.assertIn('print("[Rush] no such tier " .. tostring(tierId))', open_now)
        branch = open_now[open_now.index("if not tier then"):open_now.index("freeSpot(tierId)")]
        self.assertIn("return nil", branch)
        self.assertLess(open_now.index("if not tier then"), open_now.index("buildVein(tierId, spot)"))

    def test_unknown_forced_tier_keeps_first_spot(self) -> None:
        self.assertIn("if not tier then", self.open_now)
        self.assertLess(self.open_now.index("if not tier then"), self.open_now.index("freeSpot(tierId)"))
        first_spot = ["spot"]

        def open_now(forced, tiers):
            if forced not in tiers:
                return None
            if first_spot[0] is not None:
                spot = first_spot[0]
                first_spot[0] = None
                return spot
            return "random"

        self.assertIsNone(open_now("bogus", {"timber", "dark", "vault"}))
        self.assertEqual(["spot"], first_spot)
        self.assertEqual("spot", open_now("vault", {"timber", "dark", "vault"}))
        self.assertIsNone(first_spot[0])


if __name__ == "__main__":
    unittest.main()
