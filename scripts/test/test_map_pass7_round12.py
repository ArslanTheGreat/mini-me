"""Pass 7 round 12: DeepWell keeps a refused duplicate refund owed and retries it on the next roll."""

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

SPEC_FAIL = r"""
local player = newPlayer("RefundFail", 201)
DATA["dw_201"] = { dust = 0, pityA = 0, pityS = 0, pulls = 0, collection = { miner = 1, fighter = 1 } }
DeepWell.PULL_COOLDOWN = 0
PlayersMock.PlayerAdded:Fire(player)
SHARD_ADD_FAIL = true
local first = DeepWell.pull(player)
want(first.ok == true and first.duplicate == true, "first pull is a duplicate")
want(WalletMock.balance(player, "shards") == 450, "no refund credited on failed add, got " .. tostring(WalletMock.balance(player, "shards")))
want(DATA["dw_201"].refundOwed == 25, "refused refund is kept owed and saved, got " .. tostring(DATA["dw_201"] and DATA["dw_201"].refundOwed))
SHARD_ADD_FAIL = false
local second = DeepWell.pull(player)
want(second.ok == true, "second pull succeeds")
want(WalletMock.balance(player, "shards") == 450, "owed 25 and new duplicate 25 both paid: 400 + 50 = 450, got " .. tostring(WalletMock.balance(player, "shards")))
want(DATA["dw_201"].refundOwed == 0, "owed refund cleared after retry, got " .. tostring(DATA["dw_201"] and DATA["dw_201"].refundOwed))
print("PASS7 R12 FAIL OK")
"""

SPEC_LOAD = r"""
local player = newPlayer("OwedLoad", 202)
DATA["dw_202"] = { dust = 0, pityA = 0, pityS = 0, pulls = 0, collection = {}, refundOwed = 25 }
DeepWell.PULL_COOLDOWN = 0
PlayersMock.PlayerAdded:Fire(player)
SHARD_ADD_FAIL = false
local result = DeepWell.pull(player)
want(result.ok == true and result.duplicate == false, "fresh collection roll is not a duplicate")
want(WalletMock.balance(player, "shards") == 475, "saved owed 25 retried after spend: 500 - 50 + 25 = 475, got " .. tostring(WalletMock.balance(player, "shards")))
want(DATA["dw_202"].refundOwed == 0, "saved owed refund cleared after payment")
local owedCalls = 0
for _, call in ipairs(ADD_CALLS) do
  if call.kind == "shards" and call.amount == 25 and call.source == "deepwell duplicate" then owedCalls += 1 end
end
want(owedCalls == 1, "one owed refund paid, got " .. tostring(owedCalls))
print("PASS7 R12 LOAD OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = WELL.read_text(encoding="utf-8")

    def test_duplicate_refund_failure_is_kept_owed_and_saved(self) -> None:
        roll = self.raw[self.raw.index("local function payOwedRefund"):self.raw.index("-- Pass 4 round 6: one paid pull")]
        self.assertIn("p.refundOwed = 0", self.raw)
        self.assertIn("payOwedRefund(player, p)", roll)
        self.assertIn("p.refundOwed = (tonumber(p.refundOwed) or 0) + DeepWell.DUPLICATE_REFUND", roll)
        self.assertLess(roll.index("payOwedRefund(player, p)"), roll.index("local pityBefore"))
        self.assertIn("refundOwed = p.refundOwed or 0", self.raw)
        self.assertIn("p.refundOwed = tonumber(data.refundOwed) or 0", self.raw)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__WELL_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "well712.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_failed_refund_is_owed_then_paid_on_the_next_roll(self) -> None:
        self.run_headless(SPEC_FAIL, "PASS7 R12 FAIL OK")

    def test_saved_owed_refund_is_retried_after_reload(self) -> None:
        self.run_headless(SPEC_LOAD, "PASS7 R12 LOAD OK")


if __name__ == "__main__":
    unittest.main()
