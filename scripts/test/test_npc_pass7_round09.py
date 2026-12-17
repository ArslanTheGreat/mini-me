"""NPC pass 7 round 09: NpcTalk start dresses late models"""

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


class NpcPass7Round09(unittest.TestCase):

    def test_start_late_model(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertNotIn("if started then\n\t\treturn NpcTalk.dressed or 0", code, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
NpcTalk.start()
local late = makeModel("Person_smith", "Bram", "Bram")
table.insert(WORKSPACE_MODELS, late)
local dressed = NpcTalk.start()
want(dressed == 2, "second start dresses late model too, got " .. tostring(dressed))
local prompt = late:FindFirstChild("HG_TalkPrompt")
want(prompt ~= nil, "late model gets a talk prompt")
local player = { Name = "Tester" }
prompt.Triggered:Fire(player)
want(#SENT == 1 and SENT[1].name == "Bram", "late model talks once with its name")
print("PASS NPC PASS7 R9")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS7 R9", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R9", out)


if __name__ == "__main__":
    unittest.main()
