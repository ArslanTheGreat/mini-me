"""Card audit pass 41 round 04: truthy non-string EdgeMenu values hide floating cards."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import COMP, read


class T(unittest.TestCase):
    def test_edge_menu_truthy_guard(self) -> None:
        src = read(COMP)
        block = src[src.index("local function overlayOpen(): boolean"):src.index("-- ---------------------------------------------------------------- refresh")]
        self.assertIn('if type(edge) == "string" and string.find(edge, "%S") then', block)
        self.assertIn('if edge == true or (type(edge) == "number" and edge == edge and edge ~= 0) then', block)
        self.assertLess(block.index('if type(edge) == "string" and string.find(edge, "%S") then'),
                        block.index('if edge == true or (type(edge) == "number"'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
