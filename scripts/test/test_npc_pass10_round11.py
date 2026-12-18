"""NPC pass 10 round 11: NpcTalk orphan cleanup covers non-Model parents."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round11(unittest.TestCase):

    def test_orphan_prompt_any_parent(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local orphans = {}"):code.index("for _, item in ipairs(orphans) do")]
            self.assertIn("if parent and not isPerson(parent) then", block, path)
            self.assertNotIn('parent:IsA("Model") and not isPerson(parent)', block, path)
            self.assertIn('if parent:GetAttribute("HG_TalkDressed") == true then', block, path)


if __name__ == "__main__":
    unittest.main()
