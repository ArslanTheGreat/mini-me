"""NPC pass 20 round 14: TownFolk guards the old folder destroy on a restart"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round14(unittest.TestCase):
    def test_old_folder_destroy_is_guarded(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function TownFolk.start"):]
            seg = start.split('local holder = workspace:FindFirstChild("TownFolk")', 1)[1].split('holder = Instance.new("Folder")', 1)[0]
            self.assertIn("pcall(function()", seg, path)
            self.assertIn("holder:Destroy()", seg, path)


if __name__ == "__main__":
    unittest.main()
