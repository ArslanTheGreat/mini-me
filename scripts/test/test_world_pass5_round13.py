"""World pass 5 round 13: BETA Guidance daily pay must wait for a well and only mark paid after a real payout."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
class T(unittest.TestCase):
    def test_pay_daily_retry(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index("local function payDaily(player: Player)")
            b = s.index("-- ---------------------------------------------------------------- quest givers", a)
            block = s[a:b]
            self.assertIn("local paid = false", block, str(p))
            self.assertIn("local well = deepWell()\n\tif not well then", block, str(p))
            self.assertIn("local beforeDust = tonumber(player:GetAttribute(DUST_ATTR)) or s.lastDust or 0", block, str(p))
            self.assertIn("local ok, total = pcall(function()", block, str(p))
            self.assertIn('if ok and type(total) == "number" and total > beforeDust then', block, str(p))
            self.assertIn("slot.paid = true\n\t\t\t\tpaid = true", block, str(p))
            self.assertIn("if paid then\n\t\tstash(player, s, true)", block, str(p))
if __name__ == "__main__": unittest.main()
