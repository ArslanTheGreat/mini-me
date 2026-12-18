"""NPC pass 23 round 15: People.animateIdle guards the idle root Parent read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round15(unittest.TestCase):
    def test_idle_root_parent_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            idle = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            flat = " ".join(idle.split())
            self.assertIn("local okRootAlive, rootAlive = pcall(function() if entry.root and entry.root.Parent then return true end return false end)", flat, path)
            self.assertIn("if okRootAlive and rootAlive then", flat, path)
            self.assertIn("if entry.root and entry.root.Parent then", idle, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))
        spec = r"""
local model = People.build({
  id = "sitter", name = "Ottilie", role = "sit",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(126, 92, 140),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Good spot to watch the Deep Well." },
})
model.Parent = { _children = {} }
local entry = People.stand(model, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
want(entry ~= nil, "stander entry exists")
local root = entry.root
local mt = getmetatable(root)
local oldIndex = mt.__index
local parentReads = 0
mt.__index = function(t, k)
  if k == "Parent" then
    parentReads += 1
    if parentReads >= 2 then error("bad idle Parent read") end
  end
  return oldIndex(t, k)
end
local ok, err = pcall(function() fireHeartbeat(0.1) end)
want(ok, "heartbeat survives a failing idle root Parent read: " .. tostring(err))
want(entry.clock > 0, "idle clock advanced after failed root Parent read")
print("PASS NPC PASS23 R15")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS23 R15", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R15", out)


if __name__ == "__main__":
    unittest.main()
