"""World pass 4 round 14: BETA Guidance must save a reset daily window once."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
SAVE = '''\t-- Pass 4 round 12: a new daily window is a real state change, so save it once.
\tif reset then
\t\tstash(player, s, true)
\tend'''


class GuidanceDailyResetSaveTest(unittest.TestCase):
    def test_beta_publish_daily_saves_reset_window(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        start = src.index("local function publishDaily(player: Player)")
        block = src[start:src.index("local function publish(player: Player)", start)]
        self.assertTrue("local reset = false" in block, "beta publishDaily needs reset flag")
        self.assertTrue("\t\t\treset = true" in block, "beta resets must mark reset")
        self.assertTrue(SAVE in block, "beta publishDaily must stash reset window")
        self.assertLess(block.index("for index, task in ipairs(DAILY) do"), block.index("if reset then"), "save must follow daily loop")

    def test_map_keeps_reset_save_and_beta_has_stash(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            self.assertTrue("local function stash(" in src, f"{label} stash helper stays")
            self.assertTrue("slot.paid = false" in src, f"{label} daily reset fields stay")
        mp = MAP.read_text(encoding="utf-8")
        start = mp.index("local function publishDaily(player: Player)")
        block = mp[start:mp.index("local function publish(player: Player)", start)]
        self.assertTrue(SAVE in block, "map reset save stays")


if __name__ == "__main__":
    unittest.main()
