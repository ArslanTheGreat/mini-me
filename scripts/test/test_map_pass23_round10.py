"""Map pass 23 round 10: DeepWell.addDust calls raw tonumber on amount, so a boolean or table reward amount throws the payout path."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
DWSRV = ROOT / 'projects/hidden-gems/Server/DeepWell.luau'
class MapPass23Round10(unittest.TestCase):
    def test_add_dust_amount_type_guard(self) -> None:
        for rel in ("projects/hidden-gems/Server/DeepWell.luau", "projects/hidden-gems-beta/src/server/DeepWell.luau"):
            s = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn('local n = if type(amount) == "number" or type(amount) == "string" then tonumber(amount) else nil', s, rel)
