"""NPC pass 9 round 15: NpcTalk sanitizes corrupted talk counters."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round15(unittest.TestCase):

    def test_talk_counters_sanitized(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function safeCount(value: any): number", code, path)
            self.assertIn('safeCount(model:GetAttribute("HG_TalkCount")) + 1', code, path)
            self.assertIn('safeCount(model:GetAttribute("HG_TalkClosed")) + 1', code, path)
            self.assertNotIn('(model:GetAttribute("HG_TalkCount") or 0) + 1', code, path)
            self.assertNotIn('(model:GetAttribute("HG_TalkClosed") or 0) + 1', code, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
marlow:SetAttribute("HG_TalkCount", "oops")
marlow:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
want(marlow:GetAttribute("HG_TalkCount") == 1,
  "bad talk count resets, got " .. tostring(marlow:GetAttribute("HG_TalkCount")))
print("PASS NPC PASS9 R15")
"""
        if H.luau_binary():
            code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec,
                                   "PASS NPC PASS9 R15", "return NpcTalk")
            self.assertEqual(0, code, out)
            self.assertIn("PASS NPC PASS9 R15", out)


if __name__ == "__main__":
    unittest.main()
