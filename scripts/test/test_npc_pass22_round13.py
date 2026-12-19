"""NPC pass 22 round 13: NpcTalk.start guards both workspace descendant scans inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round13(unittest.TestCase):
    def test_start_workspace_scan_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function NpcTalk.start"):]
            main = start[start.index("local dressed, prompts, totalPrompts = 0, 0, 0"):start.index("local orphans = {}")]
            flat = " ".join(main.split())
            self.assertIn("local okModels, models = pcall(function() return workspace:GetDescendants() end)", flat, path)
            self.assertIn("if not okModels or type(models) ~= \"table\" then models = {} end", flat, path)
            self.assertIn("for _, model in ipairs(models) do", flat, path)
            orphans = start[start.index("local orphans = {}"):start.index("for _, item in ipairs(orphans) do")]
            flat = " ".join(orphans.split())
            self.assertIn("local okItems, items = pcall(function() return workspace:GetDescendants() end)", flat, path)
            self.assertIn("if not okItems or type(items) ~= \"table\" then items = {} end", flat, path)
            self.assertIn("for _, item in ipairs(items) do", flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
WORKSPACE_MODELS = {}
workspace.GetDescendants = function() error("bad workspace scan") end
local dressed = NpcTalk.start()
want(dressed == 0, "start returns zero dressed when the scan fails, got " .. tostring(dressed))
want(workspace:GetAttribute("HG_TalkPrompts") == 0, "prompt count stays zero after a failed scan")
print("PASS NPC PASS22 R13")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS22 R13", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R13", out)


if __name__ == "__main__":
    unittest.main()
