"""NPC pass 2 round 11: NpcTalk.start trusts an existing HG_Talk child to be a RemoteEvent."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h
from scripts.test import test_npc_pass1 as p1


class NpcPass2Round11(unittest.TestCase):
    def test_wrong_class_talk_remote_is_replaced(self) -> None:
        shim = p1.NPC_SHIM
        shim = shim.replace(
            'local remote = newInstance("RemoteEvent")\nremote.Name = "HG_Talk"',
            'local remote = newInstance("Folder")\nremote.Name = "HG_Talk"',
        )
        self.assertIn('newInstance("Folder")', shim)
        shim = shim.replace(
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
        old_rs = 'local ReplicatedStorage = { FindFirstChild = function(_, name) if name == "HG_Talk" then return remote end return nil end }'
        self.assertIn(old_rs, shim)
        shim = shim.replace(
            old_rs,
            "local ReplicatedStorage = { _children = {} }\n"
            "function ReplicatedStorage:FindFirstChild(name)\n"
            "  for _, c in ipairs(self._children) do if c.Name == name then return c end end\n"
            "  return nil\n"
            "end\n"
            "remote.Parent = ReplicatedStorage",
        )
        spec = r"""
WORKSPACE_MODELS = {}
local ok, err = pcall(function() return NpcTalk.start() end)
want(ok, "start must replace a wrong-class HG_Talk child: " .. tostring(err))
local now = ReplicatedStorage:FindFirstChild("HG_Talk")
want(now ~= nil and now:IsA("RemoteEvent"), "HG_Talk must end up as a RemoteEvent")
want(#ReplicatedStorage._children == 1, "the wrong-class child must be destroyed, got " .. tostring(#ReplicatedStorage._children))
print("PASS NPC P2 R11")
"""
        h.run_npctalk(spec, "PASS NPC P2 R11", shim=shim)


if __name__ == "__main__":
    unittest.main()
