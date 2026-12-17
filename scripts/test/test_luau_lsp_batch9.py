"""LUAU-LSP Batch 9: NpcTalk declares dressed before start reads it.

Source check only; no Studio Play claim. The luau-lsp run before this fix
reported "Key 'dressed' not found in table 'NpcTalk'" at NpcTalk.luau:73.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NPC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "NpcTalk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class LuauLspBatch9Test(unittest.TestCase):
    def test_npctalk_declares_dressed_before_start_reads_it(self) -> None:
        raw = NPC.read_text(encoding="utf-8")
        self.assertEqual(1, raw.count("NpcTalk.dressed = 0"))
        self.assertLess(raw.index("local NpcTalk = {}"), raw.index("NpcTalk.dressed = 0"))
        self.assertLess(raw.index("NpcTalk.dressed = 0"), raw.index("function NpcTalk.start()"))
        self.assertIn("return NpcTalk.dressed or 0", raw)
        self.assertIn("NpcTalk.dressed = dressed", raw)


if __name__ == "__main__":
    unittest.main()
