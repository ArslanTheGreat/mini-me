"""Pass 43 round 18: server save lookup is pcall guarded inside of(player)."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_of_saved_pcall(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        block = src[src.index("local function of(player)"):src.index("local function persist(player)")]
        self.assertIn("local savedOk, c = pcall(saved, player)", block)
        self.assertIn("if not savedOk then\n\t\tc = nil\n\tend", block)
        self.assertLess(block.index("local savedOk, c = pcall(saved, player)"), block.index("if c then"))
        self.assertIn("return c, Save", src[src.index("local function saved"):src.index("local function of(player)")])


if __name__ == "__main__":
    unittest.main(verbosity=2)
