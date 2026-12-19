"""NPC pass 17 round 09: NpcTalk.start guards the existing prompt IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round09(unittest.TestCase):

    def test_start_prompt_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index('local prompt = model:FindFirstChild("HG_TalkPrompt")'):code.index("local children = {}")]
            self.assertIn("local okPrompt, isPrompt = pcall(function()", block, path)
            self.assertIn('return prompt:IsA("ProximityPrompt")', block, path)
            self.assertIn("if not okPrompt or not isPrompt then", block, path)
            self.assertNotIn('if prompt and not prompt:IsA("ProximityPrompt") then', block, path)


if __name__ == "__main__":
    unittest.main()
