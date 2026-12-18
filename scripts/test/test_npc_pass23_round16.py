"""NPC pass 23 round 16: People heartbeat guards the stuck teleport CFrame write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round16(unittest.TestCase):
    def test_stuck_teleport_cframe_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):code.index("People.tracked = tracked")]
            flat = " ".join(beat.split())
            self.assertIn("pcall(function() entry.root.CFrame = CFrame.new(step, Vector3.new(target.X, target.Y, target.Z)) end)", flat, path)
            self.assertIn("entry.root.CFrame = CFrame.new(step, Vector3.new(target.X, target.Y, target.Z))", beat, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))
        spec = r"""
local model = People.build({
  id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." },
})
model.Parent = { _children = {} }
local entry = People.walkLoop(model, { Vector3.new(0, 3, 0), Vector3.new(12, 3, 0) }, 4.5)
want(entry ~= nil, "walker entry exists")
local root = entry.root
local mt = getmetatable(root)
local oldNew = mt.__newindex
mt.__newindex = function(t, k, v)
  if k == "CFrame" then error("bad teleport CFrame write") end
  return oldNew(t, k, v)
end
rawset(root, "CFrame", nil)
entry.stuckFor = 0.79
entry.nudges = 8
entry.paused = nil
entry.pause = 0
local ok, err = pcall(function() fireHeartbeat(0.1) end)
want(ok, "heartbeat survives a failing stuck teleport write: " .. tostring(err))
want(entry.nudges == 0, "stuck nudge count resets after failed teleport, got " .. tostring(entry.nudges))
print("PASS NPC PASS23 R16")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS23 R16", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R16", out)


if __name__ == "__main__":
    unittest.main()
