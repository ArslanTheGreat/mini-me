"""NPC pass 11 round 05: People.walkLoop rejects a non-finite waypoint segment length."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round05(unittest.TestCase):

    def test_segment_length_finite(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            loop = code[code.index("function People.walkLoop"):code.index("local function animateIdle")]
            self.assertIn("local firstGap = (second - first).Magnitude", loop, path)
            self.assertIn("if not finite(firstGap) or (second - first).Magnitude < MIN_SEGMENT then", loop, path)
            self.assertIn("local span = (b - a).Magnitude", loop, path)
            self.assertIn("if not finite(span) or (b - a).Magnitude < MIN_SEGMENT then", loop, path)


if __name__ == "__main__":
    unittest.main()
