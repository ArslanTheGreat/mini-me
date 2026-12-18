"""NPC pass 21 round 02: blank PersonName outside TownFolk gets no prompt"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round02(unittest.TestCase):
    def test_blank_person_name_outside_townfolk(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('model:GetAttribute("PersonName") == nil and not inTownFolk(model)', code, path)
            self.assertIn('local blankName = type(attrName) == "string" and attrName ~= "" and trim(attrName) == ""', code, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local blank = makeModel("Person_blank", "   ", "Blank")
local named = makeModel("Person_named", "Marlow", "Marlow")
WORKSPACE_MODELS = { blank, named }
local dressed = NpcTalk.start()
want(dressed == 1, "only the named person is dressed, got " .. tostring(dressed))
want(blank:FindFirstChild("HG_TalkPrompt") == nil, "blank PersonName outside TownFolk gets no prompt")
want(named:FindFirstChild("HG_TalkPrompt") ~= nil, "named person still gets a prompt")
print("PASS NPC PASS21 R2")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS21 R2", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R2", out)


if __name__ == "__main__":
    unittest.main()
