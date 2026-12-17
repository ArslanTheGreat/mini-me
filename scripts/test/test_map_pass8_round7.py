"""Pass 8 round 7: DeepWell.addDust reads Wallet.add's ok and balance correctly."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round7 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
WELL = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"

SHIM = base.SHIM.replace(
    """function WalletMock.add(player, kind, amount, source)
  table.insert(ADD_CALLS, { kind = kind, amount = amount, source = source })
  wallet[kind] = (wallet[kind] or 0) + amount""",
    """local SHARD_ADD_FAIL = false
function WalletMock.add(player, kind, amount, source)
  table.insert(ADD_CALLS, { kind = kind, amount = amount, source = source })
  if SHARD_ADD_FAIL and kind == "shards" then return false, wallet.shards end
  wallet[kind] = (wallet[kind] or 0) + amount""",
)

SPEC_NO_PROFILE = r"""
local player = newPlayer("NoProfile", 301)
local total = DeepWell.addDust(player, 10)
want(total == 510, "no-profile addDust returns the wallet balance 510, got " .. tostring(total))
want(WalletMock.balance(player, "shards") == 510, "wallet grew by 10")
print("PASS8 R7 NOPROFILE OK")
"""

SPEC_REFUSED = r"""
local player = newPlayer("Profile", 302)
DATA["dw_302"] = { dust = 500, pityA = 0, pityS = 0, pulls = 0, collection = {} }
PlayersMock.PlayerAdded:Fire(player)
SHARD_ADD_FAIL = true
local total = DeepWell.addDust(player, 10)
want(total == 500, "refused profile add keeps dust 500, got " .. tostring(total))
want(DATA["dw_302"].dust == 500, "refused add does not store false, got " .. tostring(DATA["dw_302"].dust))
want(player:GetAttribute("DW_Shards") == 500, "attribute stays 500, got " .. tostring(player:GetAttribute("DW_Shards")))
print("PASS8 R7 REFUSED OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = WELL.read_text(encoding="utf-8")

    def test_add_dust_captures_ok_added_and_balance(self) -> None:
        add = self.raw[self.raw.index("function DeepWell.addDust"):self.raw.index("local function rollRank")]
        self.assertEqual(2, add.count("local callOk, added, balance = pcall(function()"))
        self.assertEqual(2, add.count("added == false"))
        self.assertIn("if callOk and added ~= false and type(balance) == \"number\" then", add)
        self.assertIn("if not callOk or added == false then", add)
        self.assertNotIn("local ok, balance = pcall", add)

    def test_no_profile_falls_back_to_wallet_balance(self) -> None:
        add = self.raw[self.raw.index("function DeepWell.addDust"):self.raw.index("local function rollRank")]
        self.assertIn('WalletModule().balance(player, "shards")', add)
        self.assertIn("return balance", add)
        self.assertIn("return 0", add)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__WELL_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "well87.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_no_profile_and_refused_profile_add_are_handled(self) -> None:
        self.run_headless(SPEC_NO_PROFILE, "PASS8 R7 NOPROFILE OK")
        self.run_headless(SPEC_REFUSED, "PASS8 R7 REFUSED OK")


if __name__ == "__main__":
    unittest.main()
