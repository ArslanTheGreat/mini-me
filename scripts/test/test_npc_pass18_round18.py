"""NPC pass 18 round 18: NpcTalk.start guards the orphan prompt IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round18(unittest.TestCase):

    def test_orphan_prompt_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local orphans = {}"):code.index("for _, item in ipairs(orphans) do")]
            self.assertIn("local okItem, isPrompt = pcall(function()", block, path)
            self.assertIn('return item:IsA("ProximityPrompt")', block, path)
            self.assertIn('if item.Name == "HG_TalkPrompt" and okItem and isPrompt then', block, path)
            self.assertNotIn('if item.Name == "HG_TalkPrompt" and item:IsA("ProximityPrompt") then', block, path)


if __name__ == "__main__":
    unittest.main()
