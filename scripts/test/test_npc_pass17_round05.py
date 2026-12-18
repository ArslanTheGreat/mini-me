"""NPC pass 17 round 05: TownFolk.cacheDoors rejects a non-string door Name"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round05(unittest.TestCase):

    def test_cache_doors_name_string(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function cacheDoors"):code.index("local function nearestDoorway")]
            self.assertIn("local rawName = d.Name", block, path)
            self.assertIn('if type(rawName) == "string" then', block, path)
            self.assertIn("local label = string.lower(rawName)", block, path)
            self.assertNotIn("local label = string.lower(d.Name)", block, path)


if __name__ == "__main__":
    unittest.main()
