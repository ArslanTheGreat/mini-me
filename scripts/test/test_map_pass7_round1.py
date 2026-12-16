"""Pass 7 round 1: Deep Well paid pulls refuse a spend when Wallet.spend returns false."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round6 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
WELL = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"

SHIM = base.SHIM.replace(
    "local SPEND_CALLS = 0\n",
    "local SPEND_CALLS = 0\nlocal SPEND_REFUSE = false\n",
).replace(
    "  SPEND_CALLS += 1\n  if (wallet[kind] or 0) < amount then return false, wallet[kind] or 0 end",
    "  SPEND_CALLS += 1\n  if SPEND_REFUSE then return false, wallet.shards end\n  if (wallet[kind] or 0) < amount then return false, wallet[kind] or 0 end",
)

SPEC_PULL = r"""
local player = newPlayer("RefusedPull", 111)
PlayersMock.PlayerAdded:Fire(player)
SPEND_REFUSE = true
local first = DeepWell.pull(player)
want(first.ok == false, "refused spend refuses the pull, got ok=" .. tostring(first.ok))
want(first.reason == "wallet refused", "reason wallet refused, got " .. tostring(first.reason))
want(player:GetAttribute("DW_Pulls") == nil or player:GetAttribute("DW_Pulls") == 0, "no pull counted")
want(WalletMock.balance(player, "shards") == 500, "balance stays 500")
SPEND_REFUSE = false
local second = DeepWell.pull(player)
want(second.ok == true, "real spend allows the pull")
want(player:GetAttribute("DW_Pulls") == 1, "one pull after retry, got " .. tostring(player:GetAttribute("DW_Pulls")))
want(WalletMock.balance(player, "shards") == 450, "balance 450 after retry")
print("PASS7 R1 PULL OK")
"""

SPEC_BULK = r"""
local player = newPlayer("RefusedBulk", 112)
PlayersMock.PlayerAdded:Fire(player)
SPEND_REFUSE = true
local first = DeepWell.pullMany(player, 10)
want(first.ok == false, "refused bulk spend refuses the ten pull")
want(first.reason == "wallet refused", "reason wallet refused, got " .. tostring(first.reason))
want(player:GetAttribute("DW_Pulls") == nil or player:GetAttribute("DW_Pulls") == 0, "no bulk pull counted")
want(WalletMock.balance(player, "shards") == 500, "balance stays 500 after refused bulk")
SPEND_REFUSE = false
local second = DeepWell.pullMany(player, 10)
want(second.ok == true, "real spend allows the ten pull")
want(player:GetAttribute("DW_Pulls") == 10, "ten pulls after retry, got " .. tostring(player:GetAttribute("DW_Pulls")))
want(WalletMock.balance(player, "shards") < 500, "balance charged for ten pull")
print("PASS7 R1 BULK OK")
"""


class MapPass7Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = WELL.read_text(encoding="utf-8")

    def test_pull_paths_check_spend_result_not_only_pcall(self) -> None:
        self.assertEqual(2, self.raw.count("local spendOk, spent = pcall(function()"), "both spend calls check pcall and result")
        self.assertEqual(2, self.raw.count("if not spendOk or spent == false then"), "both paths refuse a false spend")
        self.assertNotIn("local spent = pcall(function()", self.raw, "old single-result pcall is gone")
        self.assertLess(self.raw.index("local spendOk, spent = pcall"), self.raw.index("if not spendOk or spent == false then"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__WELL_SOURCE__", self.raw) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "well7.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_refused_single_spend_grants_no_pull_and_retry_works(self) -> None:
        self.run_headless(SPEC_PULL, "PASS7 R1 PULL OK")

    def test_refused_bulk_spend_grants_no_ten_pull_and_retry_works(self) -> None:
        self.run_headless(SPEC_BULK, "PASS7 R1 BULK OK")


if __name__ == "__main__":
    unittest.main()
