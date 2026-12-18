"""NPC pass 14 round 16: Guidance.sweepCheck reads entry.model only on a table entry"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round16(unittest.TestCase):

    def test_sweep_entry_table_guard(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function sweepCheck"):code.index("local function payDaily")]
            self.assertIn('if type(entry) == "table" then', block, path)
            self.assertIn("item = entry.model or entry", block, path)
            self.assertIn("note(item)", block, path)
            self.assertNotIn("note(entry.model or entry)", block, path)


if __name__ == "__main__":
    unittest.main()
