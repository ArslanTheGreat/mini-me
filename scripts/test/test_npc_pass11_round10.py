"""NPC pass 11 round 10: NpcTalk.linesFor guards a malformed model argument."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round10(unittest.TestCase):

    def test_lines_for_model_guard(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function NpcTalk.linesFor"):code.index("local function inTownFolk")]
            self.assertIn("local ok, custom = pcall(customLinesFor, model)", block, path)
            self.assertIn("if ok and custom then", block, path)
            self.assertNotIn("local custom = customLinesFor(model)", block, path)


if __name__ == "__main__":
    unittest.main()
