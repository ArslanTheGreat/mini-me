"""Map pass 22 round 10: DeepWell load calls raw tonumber on stored fields, throwing on a boolean or table value."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
DWSRV = ROOT / 'projects/hidden-gems/Server/DeepWell.luau'
class MapPass22Round10(unittest.TestCase):
    def test_load_stored_numbers_guarded(self) -> None:
        s = DWSRV.read_text(encoding="utf-8")
        self.assertIn('local function storedNumber(value)', s)
        self.assertIn('p.dust = storedNumber(data.dust)', s)
        self.assertIn('p.refundOwed = storedNumber(data.refundOwed)', s)
        self.assertNotIn('tonumber(data.dust)', s)
