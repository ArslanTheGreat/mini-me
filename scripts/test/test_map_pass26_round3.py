"""Map audit pass 26 round 3: SeamRush.paid reads raw player and non-string SeamTier (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round3(unittest.TestCase):
    def test_paid_player_and_tier_guard(self) -> None:
        for raw in pair("SeamRush"):
            block = raw[raw.index("function SeamRush.paid"):raw.index("function SeamRush.openNow")]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertIn('local rawTier = seam:GetAttribute("SeamTier")', block)
            self.assertIn('local tierId = if type(rawTier) == "string" and SeamRush.NAMES[rawTier] then rawTier else "timber"', block)
            self.assertNotIn('local tierId = seam:GetAttribute("SeamTier") or "timber"', block)

if __name__ == "__main__":
    unittest.main()
