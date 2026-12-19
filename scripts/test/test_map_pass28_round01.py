"""Map audit pass 28 round 1: SeamRush.publishCarry calls SetAttribute on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round1(unittest.TestCase):
    def test_publish_carry_player_guard(self) -> None:
        for raw in pair("SeamRush"):
            block = raw[raw.index("local function publishCarry"):raw.index("-- ---------------------------------------------------------------- the beam")]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('player:SetAttribute("Rush_Carry"'))
            self.assertIn("return\n\tend", block)


if __name__ == "__main__":
    unittest.main()
