"""NPC pass 23 round 19: TownFolk.start guards attaching a built person to the folder inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round19(unittest.TestCase):
    def test_start_model_attach_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            build = code[code.index("local model = People.build(cfg)"):code.index("local safeLook")]
            flat = " ".join(build.split())
            self.assertIn("local okAttach = pcall(function() model.Parent = holder end)", flat, path)
            self.assertIn("if not okAttach then pcall(function() model:Destroy() end) continue end", flat, path)
            self.assertIn("model.Parent = holder", build, path)
        self.assertEqual(H.text(H.BETA / "server" / "TownFolk.luau"), H.text(H.MAP / "Server" / "TownFolk.luau"))


if __name__ == "__main__":
    unittest.main()
