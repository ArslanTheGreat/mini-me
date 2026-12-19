"""NPC pass 10 round 04: People.animateWalk sanitizes clock and walkPhase."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round04(unittest.TestCase):

    def test_walk_phase_finite(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function animateWalk"):code.index("local function turnBody")]
            self.assertIn("if not finite(entry.clock) then entry.clock = 0 end", block, path)
            self.assertIn("if not finite(entry.walkPhase) then entry.walkPhase = 0 end", block, path)
            self.assertLess(block.index("if not finite(entry.clock) then entry.clock = 0 end"), block.index("entry.clock = entry.clock + dt"))


if __name__ == "__main__":
    unittest.main()
