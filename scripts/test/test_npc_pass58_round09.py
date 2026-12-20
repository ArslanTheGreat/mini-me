"""Pass 58 round 09: restore enables a held prompt only when promptInRange is true."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('TalkBox'):
            s=H.text(p)
            for needle in (
                'if okAlive and alive and promptInRange(prompt) then',
                'local okEn, enabled = pcall(function()\n\t\t\t\t\treturn prompt.Enabled\n\t\t\t\tend)',
                'if okEn and enabled == false then\n\t\t\t\t\tpcall(function()\n\t\t\t\t\t\tprompt.Enabled = true\n\t\t\t\t\tend)',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
