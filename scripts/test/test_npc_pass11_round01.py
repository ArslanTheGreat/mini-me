"""NPC pass 11 round 01: People.animateIdle sanitizes a non-finite entry clock."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round01(unittest.TestCase):

    def test_idle_clock_finite(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("if not finite(entry.clock) then entry.clock = 0 end", block, path)
            self.assertIn("entry.clock = entry.clock + dt", block, path)
            self.assertNotIn("entry.clock = (entry.clock or 0) + dt", block, path)


if __name__ == "__main__":
    unittest.main()
