"""NPC pass 14 round 02: People.rigOf reads joint.C0 inside pcall before storing a base"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round02(unittest.TestCase):

    def test_rig_base_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function rigOf"):code.index("local function place")]
            self.assertIn("local okBase, base = pcall(function()", block, path)
            self.assertIn("return joint.C0", block, path)
            self.assertIn("if okBase and base ~= nil then", block, path)
            self.assertIn("rig[key] = { joint = joint, base = base }", block, path)
            self.assertNotIn("rig[key] = { joint = joint, base = joint.C0 }", block, path)


if __name__ == "__main__":
    unittest.main()
