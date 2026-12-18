"""World pass 11 round 12: Claim.restorePlots rejects non-number, non-string saved owner and last.

Fresh fault: saved.owner and saved.last went straight to tonumber, so a boolean or table in the
saved plot row errored the restore loop instead of being skipped or defaulted.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Claim.luau"


class T(unittest.TestCase):
    def test_restore_guards_owner_and_last_types(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Claim.restorePlots()"):s.index("function Claim.claim(")]
            oguard = 'if type(saved.owner) ~= "number" and type(saved.owner) ~= "string" then\n\t\t\t\tsaved.owner = "0"\n\t\t\tend'
            lguard = 'if type(saved.last) ~= "number" and type(saved.last) ~= "string" then\n\t\t\t\t\tsaved.last = "0"\n\t\t\t\tend'
            self.assertIn(oguard, block, str(p))
            self.assertIn(lguard, block, str(p))
            self.assertIn("local owner = tonumber(saved.owner)", block, str(p))
            self.assertIn("local last = tonumber(saved.last)", block, str(p))
            self.assertLess(block.index(oguard), block.index("local owner = tonumber(saved.owner)"), str(p))
            self.assertLess(block.index(lguard), block.index("local last = tonumber(saved.last)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
