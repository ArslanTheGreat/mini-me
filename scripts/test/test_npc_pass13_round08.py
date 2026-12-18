"""NPC pass 13 round 08: People heartbeat skips a non-BasePart player HumanoidRootPart"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round08(unittest.TestCase):

    def test_heartbeat_hrp_part(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):]
            self.assertIn("local isPart = false", beat, path)
            self.assertIn('local okPart, partOk = pcall(function()', beat, path)
            self.assertIn('return hrp:IsA("BasePart")', beat, path)
            self.assertIn("isPart = okPart and partOk == true", beat, path)
            self.assertLess(beat.index("if not isPart then"), beat.index("local pos = hrp and hrp.Position"), path)


if __name__ == "__main__":
    unittest.main()
