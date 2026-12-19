"""Card audit pass 41 round 18: every card-lane BETA and map pair is byte-identical."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import ART, MAP_ART, CARDS, MAP_CARDS, COMP, MAP_COMP, SERVER, MAP_SERVER, read


class T(unittest.TestCase):
    def test_all_card_copies_match(self) -> None:
        for beta, mapped, name in (
            (ART, MAP_ART, "CardArt.luau"),
            (CARDS, MAP_CARDS, "GirlCardsClient.luau"),
            (COMP, MAP_COMP, "GirlCompanions.luau"),
            (SERVER, MAP_SERVER, "GirlCards.luau"),
        ):
            with self.subTest(file=name):
                self.assertEqual(read(beta), read(mapped), "%s BETA and map copies must match" % name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
