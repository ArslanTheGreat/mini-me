"""Map audit pass 29 round 6: CuttingHouse.cut trusts a non-Instance player before Mining and UserId (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round6(unittest.TestCase):
    def test_cut_player_guard(self) -> None:
        for raw in pair("CuttingHouse"):
            block = raw[raw.index("function CuttingHouse.cut(player)"):raw.index("local before = #Mining.cores(player)")]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertIn('return false, "no player"', block)

if __name__ == "__main__":
    unittest.main()
