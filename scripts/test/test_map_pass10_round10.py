"""Pass 10 round 10 (updated by NPC pass 1): TownDresser.start keeps one guard and adds no welded parts.

NPC pass 1 replaced the pass 57 R15 welded sash, held props, paint and facing loop with a no-op
boot hook, because the classic R6 look now belongs to People.luau. This keeps the old guard and
retry rules: one start only, started set after the TownFolk folder check, and no second loop.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DRESSER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TownDresser.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DRESSER.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Dresser.start()"):]
        self.head = self.start[:self.start.index('local folder = workspace:FindFirstChild("TownFolk")')]

    def test_guard_sits_before_the_folder_check(self) -> None:
        pre = self.raw[:self.raw.index("function Dresser.start()")].rstrip()
        self.assertTrue(pre.endswith("local started = false"))
        self.assertIn("if started then", self.head)
        self.assertIn("return", self.head)
        self.assertLess(self.head.index("if started then"), self.start.index("if not folder then"))
        self.assertLess(self.start.index("if not folder then"), self.start.index("started = true"))

    def test_start_adds_no_parts_welds_or_loops(self) -> None:
        for phrase in ("Weld", "WeldConstraint", "Instance.new(\"Part\")", "Heartbeat", "dressOne",
                       "startMotion", "startFacing", "Transform =", "for _, entry in ipairs(DRESS) do"):
            self.assertNotIn(phrase, self.start, phrase)
        self.assertIn("no welded parts added", self.start)


if __name__ == "__main__":
    unittest.main()
