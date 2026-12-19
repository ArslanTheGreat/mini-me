"""Pass 19 round 4: DeepWell.addDust rounds negative and zero amounts up to one Shard."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round7 as base4
from scripts.test import test_map_pass8_round7 as shim8

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "DeepWell.luau"

SPEC = r"""
local player = newPlayer("Neg", 399)
DATA["dw_399"] = { dust = 40, pityA = 0, pityS = 0, pulls = 0, collection = {} }
PlayersMock.PlayerAdded:Fire(player)
local before = 500
local calls = #ADD_CALLS
local neg = DeepWell.addDust(player, -5)
want(neg == before, "negative addDust returns the profile dust and pays nothing, got " .. tostring(neg))
want(#ADD_CALLS == calls, "negative addDust called Wallet.add")
local zero = DeepWell.addDust(player, 0)
want(zero == before, "zero addDust returns the profile dust and pays nothing, got " .. tostring(zero))
want(#ADD_CALLS == calls, "zero addDust called Wallet.add")
print("PASS19 R4 NONPOSITIVE OK")
"""


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_nonpositive_amount_is_refused_after_the_finite_guard(self) -> None:
        for source in (self.beta, self.map):
            add = source[source.index("function DeepWell.addDust"):source.index("local function rollRank")]
            guard = "if n == nil or n ~= n or n == math.huge or n == -math.huge then"
            self.assertIn(guard, add)
            self.assertIn("if amount <= 0 then", add)
            self.assertIn("return current.dust", add)
            self.assertIn("local okWallet, current = pcall(walletShards, player)", add)
            self.assertNotIn("\n\treturn walletShards(player)", add)
            self.assertLess(add.index(guard), add.index("if amount <= 0 then"))
            after_guard = add[add.index("amount = n"):]
            self.assertLess(after_guard.index("if amount <= 0 then"), after_guard.index("local p = profiles[player]"))

    def test_headless_negative_and_zero_pay_nothing(self) -> None:
        binary = base4.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base4.SETUP.replace("__WELL_SOURCE__", self.beta) + SPEC
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "well194.spec.luau"
            path.write_text(shim8.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PASS19 R4 NONPOSITIVE OK", run.stdout)


if __name__ == "__main__":
    unittest.main()
