"""NPC pass 12 round 10: NpcTalk.clipLine trims trailing spaces after stripped punctuation"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round10(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function clipLine"):code.index("local function customLinesFor")]
            self.assertIn('line = string.gsub(tail, "%s+$", "")', block, path)
            self.assertNotIn("line = tail", block, path)


if __name__ == "__main__":
    unittest.main()
