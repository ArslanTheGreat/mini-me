"""Pass 11 round 10: GirlGear.fit refuses an unknown socket instead of indexing a nil bag list."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round11 as gbase

ROOT = pathlib.Path(__file__).resolve().parents[2]
GEAR = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlGear.luau"

SPEC_BAD_SOCKET = r"""
local p = newPlayer("Feet", 301)
PlayersMock.list = { p }
PlayersMock.PlayerAdded:Fire(p)
local ok, line = GirlGear.equip(p, "miner", "feet")
want(ok == false, "an unknown socket is refused, got " .. tostring(ok))
want(type(line) == "string" and string.find(string.lower(line), "socket") ~= nil, "refusal names the socket: " .. tostring(line))
grant("hands", "C", "seam")
local good, gline = GirlGear.equip(p, "miner", "hands")
want(good == true, "a real socket still fits: " .. tostring(gline))
print("PASS10 R10 SOCKET OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GEAR.read_text(encoding="utf-8")
        self.fit = self.raw[self.raw.index("local function fit("):self.raw.index("function GirlGear.equip(")]
        self.best = self.raw[self.raw.index("local function bestIn("):self.raw.index("-- the item must match the socket")]

    def test_fit_validates_the_socket_before_reading_the_bag(self) -> None:
        self.assertIn("if not GirlGear.VALUE[socket] then", self.fit)
        self.assertLess(self.fit.index("if not GirlGear.VALUE[socket] then"), self.fit.index("local item = bestIn(player, socket)"))
        check = self.fit[self.fit.index("if not GirlGear.VALUE[socket] then"):self.fit.index("local item = bestIn(player, socket)")]
        self.assertIn("return false", check)
        self.assertIn("socket", check.lower())

    def test_best_in_survives_a_missing_socket_list(self) -> None:
        self.assertIn("local list = bagOf(player)[socket] or {}", self.best)
        self.assertLess(self.best.index("or {}"), self.best.index("ipairs(list)"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = gbase.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = gbase.SETUP.replace("__GEAR_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "gear1010.spec.luau"
            path.write_text(gbase.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_equip_with_unknown_socket_refuses_cleanly(self) -> None:
        self.run_headless(SPEC_BAD_SOCKET, "PASS10 R10 SOCKET OK")


if __name__ == "__main__":
    unittest.main()
