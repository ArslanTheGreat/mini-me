"""NPC pass 12 round 09: NpcTalk Triggered checks the stored press time before the second press"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round09(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local previousAt = previous and previous.at", code, path)
            self.assertIn('local recent = type(previousAt) == "number" and previousAt == previousAt and math.abs(previousAt) ~= math.huge', code, path)
            self.assertIn("if previous and previous.who == model and recent and now - previousAt < NpcTalk.SECOND_PRESS then", code, path)


if __name__ == "__main__":
    unittest.main()
