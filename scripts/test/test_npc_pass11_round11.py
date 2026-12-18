"""NPC pass 11 round 11: NpcTalk.start prunes destroyed prompts from wiredPrompts."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round11(unittest.TestCase):

    def test_wired_prompt_prune(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function NpcTalk.start"):]
            self.assertIn("for prompt in pairs(wiredPrompts) do", block, path)
            self.assertIn("if not prompt.Parent then", block, path)
            self.assertIn("wiredPrompts[prompt] = nil", block, path)


if __name__ == "__main__":
    unittest.main()
