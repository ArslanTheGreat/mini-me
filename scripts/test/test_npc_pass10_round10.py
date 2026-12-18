"""NPC pass 10 round 10: NpcTalk handlers skip a destroyed previous speaker."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round10(unittest.TestCase):

    def test_destroyed_speaker_skipped(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            source = H.code_only(H.text(path))
            self.assertGreaterEqual(source.count("if previous and previous.who and previous.who.Parent then"), 2, path)
            self.assertIn("if previous and previous.who and previous.who ~= model and previous.who.Parent then", source, path)
            self.assertNotIn("if previous and previous.who then", source, path)
            self.assertNotIn("if previous and previous.who and previous.who ~= model then", source, path)


if __name__ == "__main__":
    unittest.main()
