"""NPC pass 1 round 5: TownDresser adds no welded fake parts or loops."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round05(unittest.TestCase):
    def test_town_dresser_is_clean_noop(self) -> None:
        for path in (H.BETA / "server" / "TownDresser.luau", H.MAP / "Server" / "TownDresser.luau"):
            src = H.text(path)
            code = H.code_only(src)
            for gone in ("Weld", "WeldConstraint", 'Instance.new("Part")', "Heartbeat", "Transform =",
                         "Accent sash", "buildProp", "dressOne"):
                self.assertNotIn(gone, code, gone)
            self.assertIn("local started = false", code)
            start = code[code.index("function Dresser.start()"):]
            self.assertLess(start.index("if started then"), start.index('workspace:FindFirstChild("TownFolk")'))
            self.assertLess(start.index('workspace:FindFirstChild("TownFolk")'), start.index("started = true"))
            self.assertIn("no welded parts added", code)
        self.assertEqual(
            H.text(H.BETA / "server" / "TownDresser.luau"),
            H.text(H.MAP / "Server" / "TownDresser.luau"),
            "TownDresser BETA and map copy must match",
        )


if __name__ == "__main__":
    unittest.main()
