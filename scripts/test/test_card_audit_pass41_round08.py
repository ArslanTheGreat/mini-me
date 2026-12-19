"""Card audit pass 41 round 08: openDetail rejects blank or control-character string ids."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import CARDS, read


class T(unittest.TestCase):
    def test_blank_id_guard(self) -> None:
        src = read(CARDS)
        block = src[src.index("openDetail = function(target)"):src.index("function drawPageNow()")]
        self.assertIn('local idOk = type(id) == "string" or (type(id) == "number" and id == id and id ~= math.huge and id ~= -math.huge)', block)
        self.assertIn('if type(id) == "string" and (string.match(id, "%S") == nil or string.find(id, "%c")) then\n\t\tidOk = false\n\tend', block)
        self.assertLess(block.index('local idOk = type(id) == "string"'), block.index("idOk = false"))
        self.assertLess(block.index("idOk = false"), block.index("if type(girl) ~= \"table\" or id == nil or not idOk then"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
