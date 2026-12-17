"""NPC pass 2 round 12: NpcTalk trusts an existing HG_LastLine child to be a StringValue."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h
from scripts.test import test_npc_pass1 as p1


class NpcPass2Round12(unittest.TestCase):
    def test_wrong_class_last_line_child_is_replaced(self) -> None:
        spec = r"""
local m = makeModel("Person_shopkeeper", "Marlow", "Marlow")
local fake = newInstance("Folder")
fake.Name = "HG_LastLine"
fake.Parent = m
WORKSPACE_MODELS = { m }
NpcTalk.start()
local prompt = m:FindFirstChild("HG_TalkPrompt")
want(prompt ~= nil, "talk prompt exists")
prompt.Triggered:Fire({ Name = "Tester" })
want(#SENT == 1, "trigger still sends lines")
local said = m:FindFirstChild("HG_LastLine")
want(said ~= nil and said:IsA("StringValue"), "wrong-class HG_LastLine must be replaced by a StringValue, got " .. tostring(said and said._class))
want(type(said.Value) == "string" and #said.Value > 0, "the said line is stored after talk")
print("PASS NPC P2 R12")
"""
        shim = p1.NPC_SHIM.replace(
            "  function o:Destroy() end",
            "  function o:Destroy()\n"
            "    local p = rawget(self, \"_parent\")\n"
            "    if p and rawget(p, \"_children\") then\n"
            "      for i, c in ipairs(rawget(p, \"_children\")) do\n"
            "        if c == self then table.remove(rawget(p, \"_children\"), i); break end\n"
            "      end\n"
            "    end\n"
            "    rawset(self, \"_parent\", nil)\n"
            "  end",
        )
        self.assertIn("rawset(self, \"_parent\", nil)", shim)
        h.run_npctalk(spec, "PASS NPC P2 R12", shim=shim)


if __name__ == "__main__":
    unittest.main()
