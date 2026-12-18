"""NPC pass 22 round 11: People heartbeat guards the cleanup model Parent read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round11(unittest.TestCase):
    def test_heartbeat_cleanup_parent_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):]
            flat = " ".join(beat.split())
            self.assertIn("local okParent, alive = pcall(function() return entry.model.Parent end)", flat, path)
            self.assertIn("if not okParent or not alive then table.remove(tracked, index) end", flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
setmetatable(walker, { __index = function(_, k)
  if k == "Parent" then error("bad model parent") end
  return nil
end })
fireHeartbeat(0.1)
want(true, "heartbeat survives a failing cleanup Parent read")
print("PASS NPC PASS22 R11")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS22 R11", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R11", out)


if __name__ == "__main__":
    unittest.main()
