"""NPC pass 16 round 08: NpcTalk.start sanitizes a corrupt MAX_LINE"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round08(unittest.TestCase):

    def test_start_max_line(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function NpcTalk.start()"):code.index("local remote = ReplicatedStorage:FindFirstChild")]
            self.assertIn("if type(NpcTalk.MAX_LINE) ~= \"number\"", block, path)
            self.assertIn("NpcTalk.MAX_LINE = 46", block, path)
            self.assertIn("NpcTalk.MAX_LINE = math.floor(NpcTalk.MAX_LINE)", block, path)


if __name__ == "__main__":
    unittest.main()
