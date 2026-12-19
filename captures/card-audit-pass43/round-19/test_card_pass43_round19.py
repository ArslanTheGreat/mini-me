"""Pass 43 round 19: server push repairs missing state tables before attributes are written."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_push_table_guards(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        block = src[src.index("local function push(player)"):src.index("function Cards.state(player)")]
        for token in (
            "if type(s.party) ~= \"table\" then s.party = { STARTER } end",
            "if type(s.met) ~= \"table\" then s.met = {} end",
            "if type(s.bond) ~= \"table\" then s.bond = {} end",
            "if type(s.mode) ~= \"table\" then s.mode = {} end",
        ):
            self.assertIn(token, block, token)
        self.assertLess(block.index('if not okState or type(s) ~= "table" then'),
                        block.index("if type(s.party) ~= \"table\" then s.party = { STARTER } end"))
        self.assertLess(block.index("if type(s.mode) ~= \"table\" then s.mode = {} end"),
                        block.index("local function setAttr(name, value)"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
