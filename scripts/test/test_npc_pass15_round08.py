"""NPC pass 15 round 08: People heartbeat rejects a non-Instance player Character"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round08(unittest.TestCase):

    def test_heartbeat_character_instance(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local nearest, best = nil, 1e9"):code.index("if entry.humanoid and entry.waypoints")]
            self.assertIn("local ch = player.Character", block, path)
            self.assertIn('if ch ~= nil and typeof(ch) ~= "Instance" then', block, path)
            self.assertIn("ch = nil", block, path)
            self.assertIn('local hrp = ch and ch:FindFirstChild("HumanoidRootPart")', block, path)


if __name__ == "__main__":
    unittest.main()
