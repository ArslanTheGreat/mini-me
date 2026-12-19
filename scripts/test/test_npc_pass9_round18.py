"""NPC pass 9 round 18: Guidance reused QuestPrompt keeps Priority 10."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round18(unittest.TestCase):

    def test_reused_prompt_priority(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            attach = code[code.index("local function attach"):code.index("local function bodyOf")]
            reuse = attach[attach.index("if prompt then"):attach.index("prompt = Instance.new(\"ProximityPrompt\")")]
            self.assertIn("prompt.Priority = 10", reuse, path)
            self.assertEqual(2, attach.count("prompt.Priority = 10"), path)
            self.assertIn("prompt.ActionText = \"Accept quest\"", reuse, path)
            self.assertIn("prompt.Enabled = false", reuse, path)


if __name__ == "__main__":
    unittest.main()
