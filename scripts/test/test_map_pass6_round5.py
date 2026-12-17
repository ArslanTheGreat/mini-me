"""Pass 6 round 5: beetle kind maps to GeodeGrub in CreatureLife, CreatureShells and CreatureIdle."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round10 as idle_base
from scripts.test import test_map_pass5_round12 as life_base

ROOT = pathlib.Path(__file__).resolve().parents[2]
LIFE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureLife.luau"
SHELLS = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureShells.luau"
IDLE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "CreatureIdle.luau"

SPEC_LIFE = r"""
local beetle = Instance.new("Model", "HG_Creature_W02_03")
beetle:SetAttribute("Kind", "beetle")
local _, kind = CreatureLife.kindOf(beetle)
want(kind == "GeodeGrub", "Kind beetle resolves to GeodeGrub, got " .. tostring(kind))
local rock = Instance.new("Model", "RockBeetle")
local _, rockKind = CreatureLife.kindOf(rock)
want(rockKind == "GeodeGrub", "RockBeetle model resolves to GeodeGrub, got " .. tostring(rockKind))
local grub = Instance.new("Model", "HG_Creature_W03")
grub:SetAttribute("Kind", "grub")
local _, grubKind = CreatureLife.kindOf(grub)
want(grubKind == "GeodeGrub", "Kind grub resolves to GeodeGrub, got " .. tostring(grubKind))
REAL_PRINT("PASS6 R5 LIFE OK")
"""

SPEC_IDLE = r"""
local beetle = model("HG_Creature_W02_03_beetle", "beetle", { body("Body"), part("Wing") })
attach(beetle, motor("HeadTurn"))
MODELS = { beetle }
_G.HG_CREATURE_RECOLL()
local joined = table.concat(PRINTED, "\n")
want(joined:find("GeodeGrub in VillageCavern: 3 motions", 1, true) ~= nil, "Kind beetle counts as GeodeGrub: " .. joined)
want(joined:find("RockBeetle in VillageCavern: 3 motions", 1, true) == nil, "no separate RockBeetle group: " .. joined)
want(joined:find("idle motions: 3 on 1 models", 1, true) ~= nil, "one creature gives three motions: " .. joined)
REAL_PRINT("PASS6 R5 IDLE OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.life = LIFE.read_text(encoding="utf-8")
        self.shells = SHELLS.read_text(encoding="utf-8")
        self.idle = IDLE.read_text(encoding="utf-8")

    def test_all_three_modules_map_beetle_and_rockbeetle_to_geodegrub(self) -> None:
        shared = (ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CreatureKinds.luau").read_text(encoding="utf-8")
        for phrase in ('beetle = "GeodeGrub"', 'rockbeetle = "GeodeGrub"', 'grub = "GeodeGrub"'):
            self.assertIn(phrase, shared)
        for name, source in (("CreatureLife", self.life), ("CreatureShells", self.shells), ("CreatureIdle", self.idle)):
            self.assertIn('require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CreatureKinds"))', source, name)
            self.assertIn("CreatureKinds", source, name)
            self.assertNotIn('beetle = "RockBeetle"', source, name)
            self.assertNotIn('rockbeetle = "RockBeetle"', source, name)

    def run_life(self) -> None:
        binary = life_base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = life_base.SETUP.replace("__SOURCE__", self.life) + "\n" + SPEC_LIFE
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "life6.spec.luau"
            path.write_text(life_base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PASS6 R5 LIFE OK", run.stdout)

    def run_idle(self) -> None:
        binary = idle_base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = idle_base.SETUP.replace("__SOURCE__", self.idle) + "\n" + SPEC_IDLE
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "idle6.spec.luau"
            path.write_text(idle_base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PASS6 R5 IDLE OK", run.stdout)

    def test_creature_life_kind_lookup_returns_geodegrub_for_beetle(self) -> None:
        self.run_life()

    def test_creature_idle_groups_beetle_as_geodegrub(self) -> None:
        self.run_idle()


if __name__ == "__main__":
    unittest.main()
