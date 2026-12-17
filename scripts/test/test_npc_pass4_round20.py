"""NPC pass 4 round 20: reused quest prompts are wired once"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass4Round20(unittest.TestCase):
    def test_reused_prompt_wired(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            src = H.text(path)
            code = H.code_only(src)
            self.assertIn("local wired = {}", code, path)
            attach = src[src.index("local function attach("):src.index("local function bodyOf(")]
            self.assertIn("if not wired[prompt] then", attach, path)
            self.assertIn("wired[prompt] = true", attach, path)
            self.assertGreaterEqual(attach.count("Guidance.accept(player)"), 2, path)


if __name__ == "__main__":
    unittest.main()
