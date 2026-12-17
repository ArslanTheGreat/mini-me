"""Pass 11 round 19 (updated by NPC pass 2): CastRigs is a guarded R6 no-op with no part counter."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CastRigs.luau"


class MapPass11Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function CastRigs.start()"):]

    def test_start_is_a_guarded_noop(self) -> None:
        self.assertIn("local started = false", self.raw[:self.raw.index("function CastRigs.start()")])
        self.assertIn("if started then", self.start)
        self.assertIn("return 0", self.start)
        self.assertNotIn("HG_CastRigs", self.start)
        self.assertNotIn("ROLES", self.start)

    def test_no_part_counter_or_tool_builder(self) -> None:
        self.assertNotIn("made", self.raw)
        self.assertNotIn("buildTool", self.raw)
        self.assertNotIn('Instance.new("Part")', self.raw)
        self.assertIn('print("[Cast] 0 rigs built: stock R6 folk carry no welded tools")', self.start)


if __name__ == "__main__":
    unittest.main()
