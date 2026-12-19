"""Map pass 23 round 9: DeepWell.safeWhole calls raw tonumber on any value, so a boolean or table cap input throws instead of returning 0."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
DWSRV = ROOT / 'projects/hidden-gems/Server/DeepWell.luau'
class MapPass23Round9(unittest.TestCase):
    def test_safe_whole_type_guard(self) -> None:
        for rel in ("projects/hidden-gems/Server/DeepWell.luau", "projects/hidden-gems-beta/src/server/DeepWell.luau"):
            s = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn('local function safeWhole(value, cap): number\n\tlocal n = if type(value) == "number" or type(value) == "string" then tonumber(value) else nil', s, rel)
            self.assertIn('if n == nil or n ~= n or n == math.huge or n == -math.huge or n < 0 then', s, rel)
