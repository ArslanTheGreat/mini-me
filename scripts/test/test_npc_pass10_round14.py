"""NPC pass 10 round 14: Guidance.wordsLeft rejects a non-finite time."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round14(unittest.TestCase):

    def test_words_left_finite(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function wordsLeft"):code.index("local function deepWell")]
            self.assertIn("local s = 0", block, path)
            self.assertIn("if type(seconds) == \"number\" and seconds == seconds and math.abs(seconds) ~= math.huge then", block, path)
            self.assertIn("s = math.max(0, math.floor(seconds))", block, path)
            self.assertNotIn("local s = math.max(0, math.floor(seconds))", block, path)


if __name__ == "__main__":
    unittest.main()
