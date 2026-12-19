"""NPC pass 15 round 18: TalkBox.watch sanitizes a corrupt hideAt timer"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round18(unittest.TestCase):

    def test_watch_hideat(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function watch"):code.index("remote = ReplicatedStorage:WaitForChild")]
            self.assertIn('if type(hideAt) ~= "number" or hideAt ~= hideAt or math.abs(hideAt) == math.huge then', block, path)
            self.assertIn("hideAt = 0", block, path)


if __name__ == "__main__":
    unittest.main()
