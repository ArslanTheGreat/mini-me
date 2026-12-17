"""Pass 7 round 9: CreatureShells recognises prefixed head part names such as Head_01 and Muzzle_Left."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round11 as luau_base
from scripts.test import test_map_pass6_round4 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
SHELLS = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureShells.luau"

SPEC_PREFIXED = r"""
local head01 = model("HG_Creature_W02_31_bat", "bat", { body("Body"), part("Head_01"), part("Eye_01") })
local muzzle = model("HG_Creature_W03_32_moth", "moth", { body("Body"), part("Muzzle_Left"), part("Antenna_Left") })
MODELS = { head01, muzzle }
Shells.start()
local function allParts(m)
  local out = {}
  local function walk(node)
    for _, c in ipairs(node:GetChildren()) do table.insert(out, c); walk(c) end
  end
  walk(m)
  return out
end
local function weldedTo(m, partName)
  local neck = findNeck(m)
  for _, w in ipairs(allParts(m)) do
    if w._class == "WeldConstraint" and w.Part0 == neck and w.Part1 and w.Part1.Name == partName then return true end
  end
  return false
end
for name, entry in pairs({
  bat = { m = head01, jobs = { "Head_01", "Eye_01" } },
  moth = { m = muzzle, jobs = { "Muzzle_Left", "Antenna_Left" } },
}) do
  local m = entry.m
  want(findNeck(m) ~= nil and findMotor(m) ~= nil, name .. " with prefixed head gets NeckPivot and HeadTurn")
  for _, partName in ipairs(entry.jobs) do
    want(weldedTo(m, partName), name .. " moves " .. partName .. " onto the neck pivot")
  end
end
local joined = table.concat(PRINTED, "\n")
want(joined:find("2 creatures given a neck pivot", 1, true) ~= nil, "two pivots printed: " .. joined)
REAL_PRINT("PASS7 R9 PREFIXED OK")
"""

SPEC_STEM = r"""
local skull = model("HG_Creature_W03_41_crab", "crab", { body("Shell"), part("Skull_02"), part("Claw") })
MODELS = { skull }
Shells.start()
want(findNeck(skull) ~= nil and findMotor(skull) ~= nil, "Skull_02 anchors the neck pivot")
local neck = findNeck(skull)
local skullWeld, clawWeld = false, false
local function allParts(m)
  local out = {}
  local function walk(node)
    for _, c in ipairs(node:GetChildren()) do table.insert(out, c); walk(c) end
  end
  walk(m)
  return out
end
for _, w in ipairs(allParts(skull)) do
  if w._class == "WeldConstraint" and w.Part0 == neck then
    if w.Part1 and w.Part1.Name == "Skull_02" then skullWeld = true end
    if w.Part1 and w.Part1.Name == "Claw" then clawWeld = true end
  end
end
want(skullWeld, "Skull_02 moves onto the neck pivot")
want(not clawWeld, "Claw is not treated as a head piece")
REAL_PRINT("PASS7 R9 STEM OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SHELLS.read_text(encoding="utf-8")

    def test_head_lookup_accepts_prefixed_head_names(self) -> None:
        self.assertIn("local function isHeadName(name: string): boolean", self.source)
        self.assertIn('string.match(tostring(name), "^([%a]+)")', self.source)
        head = self.source[self.source.index("local function headPart"):self.source.index("local function build")]
        self.assertIn("firstPart(model, HEAD_NAMES)", head)
        self.assertIn('d:IsA("BasePart") and isHeadName(d.Name)', head)
        self.assertIn("if isHeadName(d.Name) then", self.source)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = luau_base.SETUP.replace("__SOURCE__", self.source) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "shells79.spec.luau"
            path.write_text(luau_base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_prefixed_head_and_antenna_names_get_neck_and_motor(self) -> None:
        self.run_spec(SPEC_PREFIXED, "PASS7 R9 PREFIXED OK")

    def test_stem_match_picks_the_head_piece_and_leaves_other_parts_alone(self) -> None:
        self.run_spec(SPEC_STEM, "PASS7 R9 STEM OK")


if __name__ == "__main__":
    unittest.main()
