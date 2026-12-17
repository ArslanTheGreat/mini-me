"""Pass 6 round 4: CreatureShells finds alternate head parts and gives their creatures a neck pivot."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round11 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
SHELLS = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureShells.luau"

SPEC_ALT = r"""
local muzzle = model("HG_Creature_W02_11_moth", "moth", { body("Body"), part("Muzzle"), part("Antenna") })
local beak = model("HG_Creature_W03_12_moth", "moth", { body("Body"), part("Beak"), part("Eye") })
local skull = model("HG_Creature_W03_13_crab", "crab", { body("Shell"), part("Skull"), part("Eye") })
local eyeOnly = model("LanternMoth", "moth", { body("Body"), part("Eye"), part("Wing") })
MODELS = { muzzle, beak, skull, eyeOnly }
Shells.start()
for name, m in pairs({ muzzle = muzzle, beak = beak, skull = skull, eyeOnly = eyeOnly }) do
  local neck = findNeck(m)
  local motor = findMotor(m)
  want(neck ~= nil and motor ~= nil, name .. " gets NeckPivot and HeadTurn")
  want(motor.Part1 == neck, name .. " HeadTurn Part1 is the NeckPivot")
end
local function weldedTo(m, target)
  for _, w in ipairs(m:GetDescendants()) do
    if w._class == "WeldConstraint" and w.Part0 == findNeck(m) and w.Part1 == target then return true end
  end
  return false
end
for _, d in ipairs(muzzle:GetDescendants()) do
  if d.Name == "Muzzle" or d.Name == "Antenna" then
    want(weldedTo(muzzle, d), d.Name .. " is welded onto the neck pivot")
  end
end
local joined = table.concat(PRINTED, "\n")
want(joined:find("4 creatures given a neck pivot", 1, true) ~= nil, "four pivots printed: " .. joined)
REAL_PRINT("PASS6 R4 ALT OK")
"""

SPEC_WORM = r"""
local grub = model("HG_Creature_W03_12_grub", "grub", { body("Body"), part("Mouth"), part("Eye"), part("Cheek") })
MODELS = { grub }
Shells.start()
local neck = findNeck(grub)
local motor = findMotor(grub)
want(neck ~= nil and motor ~= nil, "grub with Mouth head gets NeckPivot and HeadTurn")
local mouthWeld = false
local cheekWeld = false
for _, w in ipairs(grub:GetDescendants()) do
  if w._class == "WeldConstraint" then
    if w.Part1 and w.Part1.Name == "Mouth" then mouthWeld = true end
    if w.Part1 and w.Part1.Name == "Cheek" then cheekWeld = true end
  end
end
want(mouthWeld, "Mouth moves onto the neck pivot")
want(not cheekWeld, "Cheek is not treated as a head part")
REAL_PRINT("PASS6 R4 WORM OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SHELLS.read_text(encoding="utf-8")

    def test_head_part_fallback_list_and_head_piece_weld(self) -> None:
        for phrase in (
            'local HEAD_NAMES = { "Head", "Crest", "Skull", "Muzzle", "Snout", "Beak", "Face", "Jaw", "Mouth", "Horn", "Tusk", "Mandible", "Frill", "Eye" }',
            "local HEAD_PIECES = {}",
            "isHeadName(d.Name)",
            "local function headPart(model)",
            "local exact = firstPart(model, HEAD_NAMES)",
            "local oldHead = headPart(model)",
            'if not body or not oldHead then',
        ):
            self.assertIn(phrase, self.source, phrase)
        self.assertNotIn('local oldHead = firstPart(model, { "Head", "Crest" })', self.source)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__SOURCE__", self.source) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "shells6.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_alternate_head_part_names_get_neck_pivots(self) -> None:
        self.run_spec(SPEC_ALT, "PASS6 R4 ALT OK")

    def test_worm_mouth_head_and_eye_only_fallback(self) -> None:
        self.assertIn('"Mouth", "Horn", "Tusk", "Mandible", "Frill", "Eye"', self.source)
        self.assertIn("HEAD_PIECES.Antenna = true", self.source)
        self.run_spec(SPEC_WORM, "PASS6 R4 WORM OK")


if __name__ == "__main__":
    unittest.main()
