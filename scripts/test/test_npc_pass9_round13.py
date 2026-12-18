"""NPC pass 9 round 13: NpcTalk re-start keeps the total talk prompt count."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round13(unittest.TestCase):

    def test_total_prompts_on_restart(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function NpcTalk.start"):]
            self.assertIn("local dressed, prompts, totalPrompts = 0, 0, 0", start, path)
            self.assertIn("totalPrompts += 1", start, path)
            self.assertIn('workspace:SetAttribute("HG_TalkPrompts", totalPrompts)', start, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
want(workspace:GetAttribute("HG_TalkPrompts") == 1, "first start counts one prompt")
NpcTalk.start()
want(workspace:GetAttribute("HG_TalkPrompts") == 1,
  "second start still counts the existing prompt, got " .. tostring(workspace:GetAttribute("HG_TalkPrompts")))
print("PASS NPC PASS9 R13")
"""
        if H.luau_binary():
            code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec,
                                   "PASS NPC PASS9 R13", "return NpcTalk")
            self.assertEqual(0, code, out)
            self.assertIn("PASS NPC PASS9 R13", out)


if __name__ == "__main__":
    unittest.main()
