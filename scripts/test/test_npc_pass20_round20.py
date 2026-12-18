"""NPC pass 20 round 20: DeepWell spawnGirls guards the old folder destroy"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round20(unittest.TestCase):
    def test_spawngirls_old_destroy_is_guarded(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function spawnGirls"):code.index("function DeepWell.pulse")]
            self.assertIn("pcall(function()", block, path)
            self.assertIn("old:Destroy()", block, path)
            self.assertIn("local offset = spots[girl.id]", block, path)


if __name__ == "__main__":
    unittest.main()
