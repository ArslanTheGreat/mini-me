"""Map pass 21 round 19: CuttingHouse.cut calls tonumber on a non-number HG_DawnUntil attribute."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/CuttingHouse.luau"
MAP = ROOT / "projects/hidden-gems/Server/CuttingHouse.luau"
class MapPass21Round19(unittest.TestCase):
    def test_dawn_until_type_checked(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn('if safeNumber(player:GetAttribute("HG_DawnUntil"), 0) > os.clock()', s)
            self.assertNotIn('tonumber(player:GetAttribute("HG_DawnUntil"))', s)
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.
