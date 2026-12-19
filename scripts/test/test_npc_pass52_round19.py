"""NPC pass 52 round 19: Guidance: setPrompts drops dead prompts from the wired table too (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round19(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/Guidance.luau"), (H.MAP, "Server/Guidance.luau")):
            s = H.text(base / rel)
            block = H.section(s, "local function setPrompts()", "setPromptsNow = setPrompts")
            self.assertIn("wired[prompt] = nil", block)
            self.assertLess(block.index("wired[prompt] = nil"), block.index("table.remove(prompts, index)"))


if __name__ == "__main__":
    unittest.main()
