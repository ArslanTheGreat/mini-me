"""Card audit pass 42 round 15: string truthy reveal-card values hide cards while the existing rules stay."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import COMP, read


class T(unittest.TestCase):
    def test_reveal_string_truthy_guard(self) -> None:
        src = read(COMP)
        block = src[src.index("local function overlayOpen(): boolean"):src.index("-- ---------------------------------------------------------------- refresh")]
        guard = 'if revealCard == "1" or revealCard == "True" then\n\t\treturn true\n\tend'
        self.assertIn(guard, block)
        self.assertIn("if revealCard == 1 or revealCard == \"true\" then", block)
        self.assertIn('if pg:GetAttribute("HG_RevealCardOpen") == true then', block)
        self.assertIn('if shown("VillageReveal", "Card") then', block)
        self.assertIn('if shown("GirlCards", "Reveal") then', block)
        self.assertIn('if shown("DeepWellGui", "Reveal") then', block)
        self.assertLess(block.index('if revealCard == 1 or revealCard == "true" then'), block.index(guard))


if __name__ == "__main__":
    unittest.main(verbosity=2)
