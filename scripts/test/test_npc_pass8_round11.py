"""NPC pass 8 round 11: talk recreates a destroyed last line on trigger"""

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


class NpcPass8Round11(unittest.TestCase):

    def test_recreate_last_line(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function lastLineFor(model)", code, path)
            self.assertIn("local said = lastLineFor(model)", code, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
local old = marlow:FindFirstChild("HG_LastLine")
want(old ~= nil, "start makes last line")
old:Destroy()
marlow:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
local said = marlow:FindFirstChild("HG_LastLine")
want(said ~= nil and said:IsA("StringValue") and said.Value ~= "",
  "trigger recreates last line, got " .. tostring(said and said.Value))
want(#SENT == 1 and #SENT[1].lines >= 1, "talk lines still sent")
print("PASS NPC PASS8 R11")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS8 R11", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS8 R11", out)


if __name__ == "__main__":
    unittest.main()
