"""Pass 9 round 7: WalletLogic.add refuses infinite amounts."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round16 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
LOGIC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "WalletLogic.luau"

SPEC_ADD = r"""
local w = Logic.blank()
w.shards = 40
local function refused(amount, label)
  local ok, balance = Logic.add(w, "shards", amount)
  want(ok == false, label .. " is refused")
  want(balance == 40, label .. " returns the current balance, got " .. tostring(balance))
  want(w.shards == 40, label .. " leaves Shards unchanged, got " .. tostring(w.shards))
end
refused(math.huge, "infinity")
refused(-math.huge, "negative infinity")
refused(0 / 0, "NaN")
refused(-2, "negative")
refused(0, "zero")
local ok, balance = Logic.add(w, "shards", 5.9)
want(ok == true and balance == 45 and w.shards == 45, "whole 5.9 still adds 5, got " .. tostring(balance))
print("PASS9 R7 ADD OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.src = LOGIC.read_text(encoding="utf-8")
        self.add = self.src[self.src.index("function WalletLogic.add"):self.src.index("function WalletLogic.spend")]

    def test_add_checks_infinity_before_floor(self) -> None:
        self.assertIn('if type(amount) ~= "number" or amount ~= amount then', self.add)
        self.assertIn("if amount <= 0 or amount == math.huge or amount == -math.huge then", self.add)
        self.assertLess(self.add.index("amount == math.huge"), self.add.index("math.floor(amount)"))

    def test_add_still_returns_false_for_a_missing_currency(self) -> None:
        self.assertIn("if wallet[kind] == nil then\n\t\treturn false, 0\n\tend", self.add)
        self.assertIn("local gain = math.floor(amount)", self.add)
        self.assertIn("if gain <= 0 then", self.add)
        self.assertIn("wallet[kind] = (wallet[kind] or 0) + gain", self.add)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__LOGIC_SOURCE__", self.src.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "wallet97.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_infinite_add_is_refused_and_normal_add_works(self) -> None:
        self.run_spec(SPEC_ADD, "PASS9 R7 ADD OK")


if __name__ == "__main__":
    unittest.main()
