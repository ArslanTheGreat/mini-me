"""Card audit pass 41 round 05: truthy reveal-card attribute values hide floating cards."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import COMP, read


class T(unittest.TestCase):
    def test_reveal_attribute_truthy_guard(self) -> None:
        src = read(COMP)
        block = src[src.index("local function overlayOpen(): boolean"):src.index("-- ---------------------------------------------------------------- refresh")]
        self.assertIn('if pg:GetAttribute("HG_RevealCardOpen") == true then', block)
        self.assertIn('local revealCard = pg:GetAttribute("HG_RevealCardOpen")', block)
        self.assertIn('if revealCard == 1 or revealCard == "true" then', block)
        self.assertLess(block.index('if pg:GetAttribute("HG_RevealCardOpen") == true then'),
                        block.index('local revealCard = pg:GetAttribute("HG_RevealCardOpen")'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
