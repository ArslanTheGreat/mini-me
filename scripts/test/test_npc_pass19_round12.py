"""NPC pass 19 round 12: NpcTalk.start guards the prompt Triggered connect inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round12(unittest.TestCase):

    def test_prompt_triggered_connect_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("if not wiredPrompts[prompt] then"):code.index("dressed += 1")]
            self.assertIn("local okConnect, connection = pcall(function()", block, path)
            self.assertIn("return prompt.Triggered:Connect(function(player)", block, path)
            self.assertIn("if okConnect then", block, path)
            self.assertIn("wiredPrompts[prompt] = true", block, path)
            self.assertNotIn("wiredPrompts[prompt] = true\n\t\t\t\tprompt.Triggered:Connect(function(player)", block, path)


if __name__ == "__main__":
    unittest.main()
