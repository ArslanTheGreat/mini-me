"""NPC pass 6 round 13: NpcTalk fallback speaker name title case"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass6Round13(unittest.TestCase):

    def test_title_name(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function titleName", code, path)
            self.assertIn("titleName(label)", code, path)
        spec = r"""
local keeper = makeModel("Person_well_keeper", "", "")
WORKSPACE_MODELS = { keeper }
local player = { Name = "Tester" }
NpcTalk.start()
keeper:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
want(#SENT == 1, "one talk sent")
want(SENT[1].name == "Well Keeper", "fallback label title-cased, got " .. tostring(SENT[1].name))
print("PASS NPC PASS6 R13")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS6 R13", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R13", out)


if __name__ == "__main__":
    unittest.main()
