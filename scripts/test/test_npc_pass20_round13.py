"""NPC pass 20 round 13: TalkBox draws a gold rule under the revealed name"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round13(unittest.TestCase):
    def test_gold_rule_under_name(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('rule.Name = "WhoRule"', code, path)
            self.assertIn("rule.BackgroundColor3 = Color3.fromRGB(186, 146, 84)", code, path)
            self.assertIn("rule.Parent = box", code, path)
            self.assertLess(code.index('rule.Name = "WhoRule"'), code.index('row.Name = "Line" .. index'), path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))


if __name__ == "__main__":
    unittest.main()
