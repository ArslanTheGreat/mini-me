"""Pass 44 round 14: the EdgeMenu attribute read is pcall guarded before it is used."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_edge_attribute_pcall(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = src[src.index("local function overlayOpen(): boolean"):src.index("-- ---------------------------------------------------------------- refresh")]
        guard = (
            "local attrOk, attrEdge = pcall(function()\n"
            "\t\treturn pg:GetAttribute(\"EdgeMenu\")\n"
            "\tend)\n"
            "\tif not attrOk then\n"
            "\t\treturn true\n"
            "\tend"
        )
        self.assertIn(guard, block)
        self.assertLess(block.index("local attrOk, attrEdge = pcall"), block.index('local edge = pg:GetAttribute("EdgeMenu")'))
        self.assertIn('if type(edge) == "string" and string.find(edge, "%S") then', block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
