"""NPC pass 13 round 03: People.stand passes the validated safeHome to place"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round03(unittest.TestCase):

    def test_stand_safehome(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function People.stand"):code.index("function People.sit")]
            self.assertIn("place(model, safeHome)", block, path)
            self.assertNotIn("place(model, home)", block, path)
            self.assertIn("home = safeHome,", block, path)


if __name__ == "__main__":
    unittest.main()
