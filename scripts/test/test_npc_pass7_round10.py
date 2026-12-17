"""NPC pass 7 round 10: NpcTalk start re-normalizes without double wiring"""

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


class NpcPass7Round10(unittest.TestCase):

    def test_rewire_guard(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local wiredPrompts = {}", code, path)
            self.assertIn("if not wiredPrompts[prompt] then", code, path)
            self.assertIn("local remoteWired = false", code, path)
            self.assertIn("if not remoteWired then", code, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
prompt.ActionText = "Use"
NpcTalk.start()
want(prompt.ActionText == "Talk", "re-start normalizes prompt ActionText, got " .. tostring(prompt.ActionText))
prompt.Triggered:Fire(player)
want(#SENT == 1, "reused prompt is wired once, got " .. tostring(#SENT))
print("PASS NPC PASS7 R10")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS7 R10", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R10", out)


if __name__ == "__main__":
    unittest.main()
