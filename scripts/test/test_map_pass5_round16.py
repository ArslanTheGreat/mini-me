"""Pass 5 round 16: WalletLogic.spend refuses bad costs before math.floor touches them."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
LOGIC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "WalletLogic.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
local Logic = (function()
__LOGIC_SOURCE__
end)()
"""

SPEC_BAD = r"""
local w = Logic.blank()
w.shards = 50
local function check(amount, label)
  local ok, balance = Logic.spend(w, "shards", amount)
  want(ok == false, label .. " is refused")
  want(balance == 50, label .. " returns the current balance, got " .. tostring(balance))
  want(w.shards == 50, label .. " leaves the wallet unchanged, got " .. tostring(w.shards))
end
check(nil, "nil")
check("10", "text")
check(0 / 0, "NaN")
check(math.huge, "infinity")
check(-math.huge, "negative infinity")
check(-5, "negative")
check(0, "zero")
check(0.5, "sub-one fraction")
check({}, "table")
local okKind, balKind = Logic.spend(w, "gold", 10)
want(okKind == false and balKind == 0, "unknown currency refuses")
want(w.shards == 50, "unknown currency leaves Shards alone")
print("PASS5 R16 BAD OK")
"""

SPEC_VALID = r"""
local w = Logic.blank()
w.shards = 50
local ok, balance = Logic.spend(w, "shards", 12.9)
want(ok == true, "whole part of 12.9 can be spent")
want(balance == 38 and w.shards == 38, "12.9 floors to 12, leaving 38, got " .. tostring(balance))
local over, overBal = Logic.spend(w, "shards", 50)
want(over == false and overBal == 38, "over-spend refuses and keeps 38")
want(w.shards == 38, "over-spend leaves the wallet at 38")
local empty, emptyBal = Logic.spend(w, "shards", 38)
want(empty == true and emptyBal == 0 and w.shards == 0, "full spend leaves 0")
local added, addBal = Logic.add(w, "glimmer", 3.9)
want(added == true and addBal == 3 and w.glimmer == 3, "add still floors 3.9 to 3")
print("PASS5 R16 VALID OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.src = LOGIC.read_text(encoding="utf-8")
        self.spend = self.src[self.src.index("function WalletLogic.spend"):self.src.index("function WalletLogic.roundTrip")]

    def test_spend_checks_the_type_before_floor(self) -> None:
        self.assertIn('if type(amount) ~= "number" or amount ~= amount then', self.spend)
        self.assertIn("local cost = math.floor(amount)", self.spend)
        self.assertLess(self.spend.index('if type(amount) ~= "number" or amount ~= amount then'),
                        self.spend.index("local cost = math.floor(amount)"))
        self.assertIn("amount == math.huge", self.spend)
        self.assertIn("amount == -math.huge", self.spend)
        self.assertIn("if cost <= 0 then", self.spend)
        self.assertNotIn("local cost = math.floor(amount)\n\tif type(amount)", self.spend)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__LOGIC_SOURCE__", self.src) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "wallet.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_bad_costs_return_false_with_unchanged_balances(self) -> None:
        self.run_spec(SPEC_BAD, "PASS5 R16 BAD OK")

    def test_valid_spends_still_floor_and_refuse_overdraw(self) -> None:
        self.run_spec(SPEC_VALID, "PASS5 R16 VALID OK")


if __name__ == "__main__":
    unittest.main()
