"""Reveal fires once at full bond and closes clean"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_reveal(self) -> None:
        doc_text(self)
        e2e_text(self)
        srv = read(SERVER)
        cl = read(CLIENT)
        bond = between(srv, "function Cards.addBond(player: Player, girlId: string, amount, source: string)", "local function awardFirstFind")
        for token in ("after >= bar and not s.revealed[girlId]", "s.revealed[girlId] = true", "revealEvent:FireClient(player, Cards.state(player), girlId)", "persist(player)"):
            self.assertIn(token, bond, token)
        for token in ("RevealEv.OnClientEvent:Connect", "announceCard(girlId)", "playerGui:SetAttribute(\"HG_RevealCardOpen\", true)", "playerGui:SetAttribute(\"HG_RevealCardOpen\", false)"):
            self.assertIn(token, cl, token)
        r = e2e_run()
        self.assertIn("STEP 5 OK reveal", r.stdout)
        self.assertIn("fires once", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
