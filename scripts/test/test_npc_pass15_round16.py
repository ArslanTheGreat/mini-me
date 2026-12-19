"""NPC pass 15 round 16: NpcTalk.start sanitizes a corrupt HOLD_SECONDS"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round16(unittest.TestCase):

    def test_start_hold_seconds(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function NpcTalk.start()"):code.index("local remote = ReplicatedStorage")]
            self.assertIn('if type(NpcTalk.HOLD_SECONDS) ~= "number"', block, path)
            self.assertIn("NpcTalk.HOLD_SECONDS = 25", block, path)


if __name__ == "__main__":
    unittest.main()
