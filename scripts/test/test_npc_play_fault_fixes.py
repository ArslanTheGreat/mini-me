"""NPC faults found in real Studio Play on BETA v828 (TEST ONLY, 0 Play frames).

Source checks on the BETA files and their map copies. One test per Play fault:
1. TownFolk / People rig must be the seven-part blocky R6, no R15 or LEGO hands.
2. The talk header must show the proper display name ("Pip"), not a raw model name.
3. A mouse click or tap on an NPC opens the talk box like the E prompt.
4. HG_Cast "Bram Oakes" has no Humanoid; its custom TalkPrompt must open the talk box.
5. The shopkeeper quest prompt must not hide the talk prompt; both must stay reachable.
"""

from __future__ import annotations

import sys
import unittest

ROOT = __import__("pathlib").Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPlayFaultFixes(unittest.TestCase):
    def test_fault1_r6_seven_part_blocky_body(self) -> None:
        beta = H.BETA / "server" / "People.luau"
        map_path = H.MAP / "Server" / "People.luau"
        self.assertEqual(H.text(beta), H.text(map_path))
        for path in (beta, map_path):
            code = H.code_only(H.text(path))
            self.assertIn("local function r6RigOk", code, path)
            self.assertIn("baseParts == 7", code, path)
            for bad in ("UpperTorso", "LowerTorso", "Left Hand", "Right Hand"):
                self.assertIn('"%s"' % bad, code, path)
            self.assertIn("okR6 = r6RigOk(model, human)", code, path)
            self.assertIn("Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)", code, path)
            self.assertNotIn("HumanoidRigType.R15", code, path)
        town = H.code_only(H.text(H.BETA / "server" / "TownFolk.luau"))
        self.assertIn("rig R6", town)
        self.assertNotIn("rig R15", town)

    def test_fault2_talk_header_uses_display_name(self) -> None:
        beta = H.BETA / "server" / "NpcTalk.luau"
        map_path = H.MAP / "Server" / "NpcTalk.luau"
        self.assertEqual(H.text(beta), H.text(map_path))
        for path in (beta, map_path):
            code = H.code_only(H.text(path))
            self.assertIn("NpcTalk.NAMES = {", code, path)
            self.assertIn('sweeper = "Pip"', code, path)
            self.assertIn('model:GetAttribute("PersonId")', code, path)
            self.assertIn("local known = NpcTalk.NAMES[trim(personId)]", code, path)
            self.assertIn("local displayName = nameFor(model)", code, path)
            self.assertIn("remote:FireClient(player, displayName, lines)", code, path)
        people = H.code_only(H.text(H.BETA / "server" / "People.luau"))
        self.assertIn('model:SetAttribute("PersonName"', people)
        self.assertIn("if nameText and nameText ~= \"\" then nameText else idText", people)

    def test_fault3_mouse_click_opens_talk_box(self) -> None:
        beta = H.BETA / "server" / "NpcTalk.luau"
        map_path = H.MAP / "Server" / "NpcTalk.luau"
        self.assertEqual(H.text(beta), H.text(map_path))
        for path in (beta, map_path):
            code = H.code_only(H.text(path))
            self.assertIn("local function clickSpeak(player, model)", code, path)
            self.assertIn("local function attachClick(model)", code, path)
            self.assertIn('detector.Name = "HG_TalkClick"', code, path)
            self.assertIn("detector.MouseClick:Connect(function(player)", code, path)
            self.assertIn("clickSpeak(player, model)", code, path)
            self.assertIn("host.CanQuery = true", code, path)
            self.assertIn("attachClick(model)", code, path)

    def test_fault4_hg_cast_talk_prompt_opens_talk_box(self) -> None:
        beta = H.BETA / "server" / "NpcTalk.luau"
        map_path = H.MAP / "Server" / "NpcTalk.luau"
        self.assertEqual(H.text(beta), H.text(map_path))
        for path in (beta, map_path):
            code = H.code_only(H.text(path))
            self.assertIn("local function isCastNpc(model)", code, path)
            self.assertIn('if name == "HG_Cast" then', code, path)
            self.assertIn("if isPerson(model) or isCastNpc(model) then", code, path)
            self.assertIn("if not prompt and isCastNpc(model) then", code, path)
            self.assertIn('model:FindFirstChild("TalkPrompt", true)', code, path)
            self.assertIn("local keepObjectText = prompt and prompt.Name == \"TalkPrompt\"", code, path)
            # The existing Humanoid requirement in isPerson stays for People models.
            self.assertIn("if not okHuman or not hasHuman then", code, path)

    def test_fault5_shopkeeper_quest_and_talk_prompts_both_reachable(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            attach = code[code.index("local function attach"):code.index("local function bodyOf")]
            self.assertEqual(2, attach.count("pcall(function() prompt.Priority = 10 end)"), path)
            self.assertEqual(2, attach.count("prompt.Exclusivity = Enum.ProximityPromptExclusivity.OnePerButton"), path)
            self.assertEqual(2, attach.count("prompt.KeyboardKeyCode = Enum.KeyCode.G"), path)
            self.assertNotIn("\n\t\tprompt.Priority = 10\n", attach, path)
        talk_beta = H.BETA / "server" / "NpcTalk.luau"
        talk_map = H.MAP / "Server" / "NpcTalk.luau"
        self.assertEqual(H.text(talk_beta), H.text(talk_map))
        for path in (talk_beta, talk_map):
            code = H.code_only(H.text(path))
            start = code[code.index("function NpcTalk.start"):]
            self.assertIn("prompt.Exclusivity = Enum.ProximityPromptExclusivity.OnePerButton", start, path)
            self.assertIn("prompt.KeyboardKeyCode = Enum.KeyCode.E", start, path)


if __name__ == "__main__":
    unittest.main()
