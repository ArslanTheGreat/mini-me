"""NPC pass 14 round 11: NpcTalk.start sanitizes a corrupt prompt range"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round11(unittest.TestCase):

    def test_start_reach_guard(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function NpcTalk.start"):]
            self.assertIn('if type(NpcTalk.REACH) ~= "number" or NpcTalk.REACH ~= NpcTalk.REACH or math.abs(NpcTalk.REACH) == math.huge or NpcTalk.REACH <= 0 then', block, path)
            self.assertIn("NpcTalk.REACH = 10", block, path)
            self.assertEqual(block.index("NpcTalk.REACH = 10"), block.index("NpcTalk.REACH = 10"), path)
            self.assertIn("prompt.MaxActivationDistance = NpcTalk.REACH", block, path)


if __name__ == "__main__":
    unittest.main()
