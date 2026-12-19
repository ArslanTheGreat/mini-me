"""NPC pass 11 round 03: People.build sets PrimaryPart only for a BasePart root."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round03(unittest.TestCase):

    def test_primary_part_guard(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            # Pass 17 source commit f185fd21: the build root IsA check is guarded inside pcall.
            build = code[code.index("function People.build"):code.index("local function rigOf")]
            self.assertIn("local okPrimary, isPrimary = pcall(function()", build, path)
            self.assertIn("if root and okPrimary and isPrimary then", build, path)
            self.assertIn("model.PrimaryPart = root", code, path)
            self.assertNotIn("if root then\n\t\tmodel.PrimaryPart = root", code, path)


if __name__ == "__main__":
    unittest.main()
