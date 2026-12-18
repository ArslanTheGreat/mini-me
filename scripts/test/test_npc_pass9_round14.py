"""NPC pass 9 round 14: NpcTalk.start removes orphan talk prompts."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round14(unittest.TestCase):

    def test_orphan_prompt_cleanup(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function NpcTalk.start"):]
            self.assertIn("local orphans = {}", start, path)
            # Pass 18 source commit a8b8ad584: the orphan prompt IsA check is guarded inside pcall.
            self.assertIn("local okItem, isPrompt = pcall(function()", start, path)
            self.assertIn('return item:IsA("ProximityPrompt")', start, path)
            self.assertIn('if item.Name == "HG_TalkPrompt" and okItem and isPrompt then', start, path)
            self.assertIn("if parent and not isPerson(parent) then", start, path)
            self.assertIn("table.insert(orphans, item)", start, path)
            self.assertIn("for _, item in ipairs(orphans) do", start, path)
            self.assertIn("item:Destroy()", start, path)
            self.assertLess(start.index("item:Destroy()"), start.index('workspace:SetAttribute("HG_TalkPrompts"'), path)
            self.assertIn('parent:SetAttribute("HG_TalkDressed", nil)', start, path)


if __name__ == "__main__":
    unittest.main()
