"""NPC pass 10 round 09: TownFolk floor and overlap filters handle a missing folder."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round09(unittest.TestCase):

    def test_filter_without_townfolk_folder(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            floor = code[code.index("local function floorAt"):code.index("local function clearAt")]
            clear = code[code.index("local function clearAt"):code.index("local doors:")]
            for block, name in ((floor, "floorAt"), (clear, "clearAt")):
                self.assertIn('local folkFolder = workspace:FindFirstChild("TownFolk")', block, name)
                self.assertIn("params.FilterDescendantsInstances = if folkFolder then { folkFolder } else {}", block, name)
                self.assertNotIn('params.FilterDescendantsInstances = { workspace:FindFirstChild("TownFolk") }', block, name)


if __name__ == "__main__":
    unittest.main()
