"""NPC pass 1 round 6: CastRigs retired as R6-safe no-op, no dead R15 tools."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round06(unittest.TestCase):
    def test_castrigs_builds_nothing(self) -> None:
        for path in (H.BETA / "server" / "CastRigs.luau", H.MAP / "Server" / "CastRigs.luau"):
            src = H.text(path)
            code = H.code_only(src)
            for gone in ('Instance.new("Part")', "WeldConstraint", "Motor6D", "WorkShoulder", "ROLES", "buildTool"):
                self.assertNotIn(gone, code, gone)
            self.assertNotIn('Instance.new("Folder")', code)
            self.assertIn("0 rigs built", code)
            self.assertIn("no welded tools", code)
            self.assertIn("return 0", code)
        self.assertEqual(
            H.text(H.BETA / "server" / "CastRigs.luau"),
            H.text(H.MAP / "Server" / "CastRigs.luau"),
            "CastRigs BETA and map copy must match",
        )


if __name__ == "__main__":
    unittest.main()
