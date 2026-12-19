"""NPC pass 9 round 07: blinkEyes skips destroyed eye frames and bad timing."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round07(unittest.TestCase):

    def test_blink_guards(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            blink = code[code.index("local function blinkEyes"):code.index("local function faceOn")]
            self.assertIn("local clock = finite(entry.clock) and entry.clock or 0", blink, path)
            self.assertIn("local phase = finite(entry.phase) and entry.phase or 0", blink, path)
            self.assertIn("if eye.frame and eye.frame.Parent then", blink, path)
            self.assertNotIn("((entry.clock or 0) + (entry.phase or 0) * 0.7) % 8.8", blink, path)


if __name__ == "__main__":
    unittest.main()
