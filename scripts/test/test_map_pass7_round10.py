"""Pass 7 round 10: moth resolves to one kind name, LanternMoth, in all three creature modules."""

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
local glow = Instance.new("Model", "GlowMoth")
local moth = Instance.new("Model", "HG_Creature_W02_02_moth")
moth:SetAttribute("Kind", "moth")
local _, glowKind = CreatureLife.kindOf(glow)
local _, mothKind = CreatureLife.kindOf(moth)
want(glowKind == "LanternMoth", "GlowMoth model resolves to LanternMoth, got " .. tostring(glowKind))
want(mothKind == "LanternMoth", "Kind moth resolves to LanternMoth, got " .. tostring(mothKind))
REAL_PRINT("PASS7 R10 LIFE OK")
"""

SPEC_IDLE = r"""
local moth = model("HG_Creature_W02_02_moth", "moth", { body("Body"), part("Wing") })
attach(moth, motor("HeadTurn"))
MODELS = { moth }
_G.HG_CREATURE_RECOLL()
local joined = table.concat(PRINTED, "\n")
want(joined:find("LanternMoth in VillageCavern: 3 motions", 1, true) ~= nil, "moth counts as LanternMoth: " .. joined)
want(joined:find("GlowMoth in VillageCavern", 1, true) == nil, "no separate GlowMoth group: " .. joined)
want(joined:find("idle motions: 3 on 1 models", 1, true) ~= nil, "one creature gives three motions: " .. joined)
REAL_PRINT("PASS7 R10 IDLE OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.life = LIFE.read_text(encoding="utf-8")
        self.shells = SHELLS.read_text(encoding="utf-8")
        self.idle = IDLE.read_text(encoding="utf-8")

    def test_all_three_modules_use_lanternmoth_for_moth(self) -> None:
        shared = (ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CreatureKinds.luau").read_text(encoding="utf-8")
        for phrase in ('moth = "LanternMoth"', 'glowmoth = "LanternMoth"', 'lanternmoth = "LanternMoth"'):
            self.assertIn(phrase, shared)
        for name, source in (("CreatureLife", self.life), ("CreatureShells", self.shells), ("CreatureIdle", self.idle)):
            self.assertIn('require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CreatureKinds"))', source, name)
            self.assertNotIn('moth = "GlowMoth"', source, name)
            self.assertNotIn('glowmoth = "GlowMoth"', source, name)

    def run_life(self) -> None:
        binary = life_base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = life_base.SETUP.replace("__SOURCE__", self.life) + "\n" + SPEC_LIFE
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "life710.spec.luau"
            path.write_text(life_base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PASS7 R10 LIFE OK", run.stdout)

    def run_idle(self) -> None:
        binary = idle_base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = idle_base.SETUP.replace("__SOURCE__", self.idle) + "\n" + SPEC_IDLE
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "idle710.spec.luau"
            path.write_text(idle_base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PASS7 R10 IDLE OK", run.stdout)

    def test_creature_life_resolves_a_moth_to_lanternmoth(self) -> None:
        self.run_life()

    def test_creature_idle_groups_a_moth_as_lanternmoth(self) -> None:
        self.run_idle()


if __name__ == "__main__":
    unittest.main()
