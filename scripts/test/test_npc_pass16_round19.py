"""NPC pass 16 round 19: DeepWell.endPaidPull sanitizes a corrupt PULL_COOLDOWN"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round19(unittest.TestCase):

    def test_end_pull_cooldown(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function endPaidPull"):code.index("local function paidPull")]
            self.assertIn("local cooldown = DeepWell.PULL_COOLDOWN", block, path)
            self.assertIn('if type(cooldown) ~= "number"', block, path)
            self.assertIn("cooldown = 0.5", block, path)
            self.assertIn("nextPullAt[player] = os.clock() + cooldown", block, path)


if __name__ == "__main__":
    unittest.main()
