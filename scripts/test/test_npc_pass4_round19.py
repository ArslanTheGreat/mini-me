"""NPC pass 4 round 19: reused quest prompts get the layout distance"""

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


class NpcPass4Round19(unittest.TestCase):
    def test_reused_prompt_distance(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            src = H.text(path)
            attach = src[src.index("local function attach("):src.index("local function bodyOf(")]
            reuse = attach[attach.index("if prompt then"):attach.index("prompt = Instance.new")]
            # World pass 6 round 10 (ae064bcd): BETA matches the map at distance 9.
            distance = 9
            self.assertIn(f"prompt.MaxActivationDistance = {distance}", reuse, path)
            fresh = attach[attach.index("prompt = Instance.new"):]
            self.assertIn(f"prompt.MaxActivationDistance = {distance}", fresh, path)


if __name__ == "__main__":
    unittest.main()
