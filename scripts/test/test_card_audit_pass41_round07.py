"""Card audit pass 41 round 07: hide cards while PlayerGui is missing; keep reveal/cinema/Deep Well/B rules."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import COMP, read


class T(unittest.TestCase):
    def test_overlay_rules_and_missing_player_gui(self) -> None:
        src = read(COMP)
        block = src[src.index("local function overlayOpen(): boolean"):src.index("-- ---------------------------------------------------------------- refresh")]
        self.assertIn("local pg = player:FindFirstChild(\"PlayerGui\")\n\tif not pg then\n\t\treturn true\n\tend", block)
        for token in (
            'if shown("VillageReveal", "Card") then',
            'if shown("GirlCards", "Reveal") then',
            'if shown("DeepWellGui", "Reveal") then',
            "local cardsOn = true",
            "if input.KeyCode == Enum.KeyCode.B then",
            "cardsOn = not cardsOn",
            "local show = cardsOn and not overlayOpen()",
            "c.gui.Enabled = show",
        ):
            self.assertIn(token, src, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
