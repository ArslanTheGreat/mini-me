"""Lane mirrors: every edited lane file has a byte-identical map copy and no real art file was added."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round15(self) -> None:
        load_audit(self)
        pairs = [
            (BETA_ROOT / "shared" / "CardArt.luau", MAP_ROOT / "Shared" / "CardArt.luau"),
            (BETA_ROOT / "shared" / "Roster.luau", MAP_ROOT / "Shared" / "Roster.luau"),
            (BETA_ROOT / "client" / "GirlCardsClient.luau", MAP_ROOT / "Client" / "GirlCardsClient.luau"),
            (BETA_ROOT / "client" / "GirlCompanions.luau", MAP_ROOT / "Client" / "GirlCompanions.luau"),
            (BETA_ROOT / "server" / "GirlCards.luau", MAP_ROOT / "Server" / "GirlCards.luau"),
            (BETA_ROOT / "server" / "FindTruth.luau", MAP_ROOT / "Server" / "FindTruth.luau"),
            (BETA_ROOT / "server" / "FindGround.luau", MAP_ROOT / "Server" / "FindGround.luau"),
        ]
        for a, b in pairs:
            self.assertEqual(read(a), read(b), f"{a.name} mirror")
        for folder in (ASSETS, MAP_ASSETS):
            if folder.exists():
                self.assertEqual([p.name for p in folder.glob("*.jpg")], [], folder)


if __name__ == "__main__":
    unittest.main(verbosity=2)
