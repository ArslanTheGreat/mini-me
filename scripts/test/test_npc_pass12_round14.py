"""NPC pass 12 round 14: Guidance.attach rejects a non-Instance target before GetChildren"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round14(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function attach"):code.index("local function bodyOf")]
            self.assertIn('if not inst or typeof(inst) ~= "Instance" then', block, path)
            self.assertIn("return nil", block, path)


if __name__ == "__main__":
    unittest.main()
