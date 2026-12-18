"""NPC pass 21 round 07: boolean talk hold true is ignored instead of freezing a walker forever"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round07(unittest.TestCase):
    def test_boolean_hold_ignored(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("elseif hold == true then\n\t\t\t\theld = false", code, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
walker:SetAttribute("HG_TalkHold", true)
local before = #MOVES
fireHeartbeat(0.1)
want((entry.pause or 0) <= 0, "legacy boolean hold must not pause the walker, pause " .. tostring(entry.pause))
want(#MOVES == before, "legacy boolean hold must not stop the walker")
print("PASS NPC PASS21 R7")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS21 R7", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R7", out)


if __name__ == "__main__":
    unittest.main()
