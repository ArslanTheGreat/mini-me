"""Pass 44 round 18: of(player) rejects a broken non-table save before using it."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_saved_table_type_guard(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        block = src[src.index("local function of(player)"):src.index("local function persist(player)")]
        self.assertIn("local savedOk, c = pcall(saved, player)", block)
        self.assertIn("if not savedOk then\n\t\tc = nil\n\tend", block)
        self.assertIn('if c ~= nil and type(c) ~= "table" then\n\t\tc = nil\n\tend', block)
        self.assertLess(block.index('if c ~= nil and type(c) ~= "table" then'), block.index("if c then"))
        self.assertIn("state[player] = s", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
