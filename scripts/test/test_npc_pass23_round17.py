"""NPC pass 23 round 17: People heartbeat guards the player Character read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round17(unittest.TestCase):
    def test_heartbeat_character_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):code.index("People.tracked = tracked")]
            flat = " ".join(beat.split())
            self.assertIn("local okChar, ch = pcall(function() local ch = player.Character return ch end)", flat, path)
            self.assertIn("if not okChar then ch = nil end", flat, path)
            self.assertIn("local ch = player.Character", beat, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))
        spec = r"""
local walker = People.build({
  id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." },
})
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
local bad = setmetatable({ Name = "BadPlayer" }, {
  __index = function(_, k)
    if k == "Character" then error("bad character read") end
    return nil
  end,
})
ACTIVE_PLAYERS = { bad }
local ok, err = pcall(function() fireHeartbeat(0.1) end)
want(ok, "heartbeat survives a failing player Character read: " .. tostring(err))
want(entry.clock > 0, "walker still animates after failed player Character read")
print("PASS NPC PASS23 R17")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS23 R17", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R17", out)


if __name__ == "__main__":
    unittest.main()
