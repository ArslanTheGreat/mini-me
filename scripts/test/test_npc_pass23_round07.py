"""NPC pass 23 round 07: NpcTalk.start guards the remote FindFirstChild lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round07(unittest.TestCase):
    def test_start_remote_lookup_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function NpcTalk.start"):]
            flat = " ".join(start.split())
            self.assertIn("local okRemoteFind, remote = pcall(function() local remote = ReplicatedStorage:FindFirstChild(NpcTalk.REMOTE) return remote end)", flat, path)
            self.assertIn("if not okRemoteFind then remote = nil end", flat, path)
            self.assertIn("local remote = ReplicatedStorage:FindFirstChild(NpcTalk.REMOTE)", start, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local original = ReplicatedStorage.FindFirstChild
ReplicatedStorage.FindFirstChild = function() error("bad remote lookup") end
local ok, dressed = pcall(function() return NpcTalk.start() end)
ReplicatedStorage.FindFirstChild = original
want(ok, "start survives a failing remote lookup: " .. tostring(dressed))
want(dressed == 1, "start still dresses the person, got " .. tostring(dressed))
want(marlow:FindFirstChild("HG_TalkPrompt") ~= nil, "prompt exists after a failed remote lookup")
want(ReplicatedStorage:FindFirstChild("HG_Talk") ~= nil, "a fresh HG_Talk remote is created")
print("PASS NPC PASS23 R7")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS23 R7", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R7", out)


if __name__ == "__main__":
    unittest.main()
