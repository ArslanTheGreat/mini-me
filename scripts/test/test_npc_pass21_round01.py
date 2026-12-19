"""NPC pass 21 round 01: NpcTalk parses cleanly and walker speed clamps to 24"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round01(unittest.TestCase):
    def test_npctalk_parses_and_speed_clamps(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            src = H.text(path)
            self.assertEqual(1, src.count("NpcTalk.LINES = {"), path)
            self.assertEqual(1, src.count("NpcTalk.DEFAULT = {"), path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))
        code, out = H.run_luau(
            H.NPC_SHIM,
            H.text(H.BETA / "server" / "NpcTalk.luau"),
            'print("PASS NPC PASS21 R1 TALK")\n',
            "PASS NPC PASS21 R1 TALK",
            "return NpcTalk",
        )
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R1 TALK", out)
        spec = r"""
local fast = People.build({ id = "walker_fast", name = "Fast", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
fast.Parent = { _children = {} }
local fe = People.walkLoop(fast, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 30)
want(fe ~= nil, "fast walker starts")
want(fast:FindFirstChildOfClass("Humanoid").WalkSpeed == 24,
  "high speed clamps to 24, got " .. tostring(fast:FindFirstChildOfClass("Humanoid").WalkSpeed))
local slow = People.build({ id = "walker_slow", name = "Slow", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
slow.Parent = { _children = {} }
People.walkLoop(slow, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 0)
want(slow:FindFirstChildOfClass("Humanoid").WalkSpeed == 5, "zero speed falls back to 5")
print("PASS NPC PASS21 R1 PEOPLE")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS21 R1 PEOPLE", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R1 PEOPLE", out)


if __name__ == "__main__":
    unittest.main()
