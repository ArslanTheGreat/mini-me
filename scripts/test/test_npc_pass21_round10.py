"""NPC pass 21 round 10: NpcTalk start guards destroying a wrong-class old remote"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round10(unittest.TestCase):
    def test_old_remote_destroy_guarded(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("if remote and (not okRemote or not isRemote) then"):code.index("if not remote then")]
            self.assertIn("pcall(function()", block, path)
            self.assertIn("remote:Destroy()", block, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local stale = newInstance("StringValue")
stale.Name = "HG_Talk"
stale.Parent = ReplicatedStorage
stale.Destroy = function() error("cannot destroy old remote") end
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
local dressed = NpcTalk.start()
want(dressed == 1, "townsperson dressed")
local fresh = nil
for _, child in ipairs(ReplicatedStorage:GetChildren()) do
  if child.Name == "HG_Talk" and child:IsA("RemoteEvent") then fresh = child end
end
want(fresh ~= nil, "fresh remote created")
marlow:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
want(#SENT == 1, "talk works with the fresh remote")
print("PASS NPC PASS21 R10")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS21 R10", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R10", out)


if __name__ == "__main__":
    unittest.main()
