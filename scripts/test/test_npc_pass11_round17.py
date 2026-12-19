"""NPC pass 11 round 17: Guidance.coreSpot and benchSpot validate their target positions."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round17(unittest.TestCase):

    def test_core_and_bench_spot_guard(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            core = code[code.index("local function coreSpot"):code.index("local function benchSpot")]
            bench = code[code.index("local function benchSpot"):code.index("local function spotFor")]
            for block, name in ((core, "core"), (bench, "bench")):
                self.assertIn("local pos = " + name + ".Position", block, path)
                self.assertIn("if pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then", block, path)
                self.assertNotIn("return " + name + ".Position", block, path)


if __name__ == "__main__":
    unittest.main()
