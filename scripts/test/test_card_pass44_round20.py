"""Pass 44 round 20: addBond logs a guarded reveal FireClient failure instead of throwing."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_reveal_pcall_result_logged(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        block = src[src.index("function Cards.addBond(player: Player, girlId: string, amount, source: string)"):src.index("function Cards.meet(player: Player, girlId: string)")]
        for token in (
            "local revealOk, revealErr = pcall(function()",
            "revealEvent:FireClient(player, Cards.state(player), girlId)",
            "if not revealOk then",
            'print("[Cards] reveal failed: " .. tostring(revealErr))',
        ):
            self.assertIn(token, block, token)
        self.assertLess(block.index("local revealOk, revealErr = pcall(function()"), block.index("revealEvent:FireClient"))
        self.assertLess(block.index("revealEvent:FireClient"), block.index("if not revealOk then"))
        self.assertIn("persist(player)", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
