"""NPC pass 16 round 09: NpcTalk.start sanitizes a corrupt SECOND_PRESS"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round09(unittest.TestCase):

    def test_start_second_press(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function NpcTalk.start()"):code.index("local remote = ReplicatedStorage:FindFirstChild")]
            self.assertIn("if type(NpcTalk.SECOND_PRESS) ~= \"number\"", block, path)
            self.assertIn("NpcTalk.SECOND_PRESS = 12", block, path)


if __name__ == "__main__":
    unittest.main()
