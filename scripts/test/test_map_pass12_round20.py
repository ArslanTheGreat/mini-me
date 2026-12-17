"""Pass 12 round 20: OreNodes.dress normalises a lowercase Grade letter to uppercase."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "OreNodes.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local OUT = {}
local realPrint = print
print = function(...)
  local parts = {}
  for i = 1, select("#", ...) do parts[#parts + 1] = tostring(select(i, ...)) end
  OUT[#OUT + 1] = table.concat(parts, " ")
  realPrint(...)
end
local LETTERS = { "I", "II", "III", "IV", "V" }
local GradeLabel = {}
function GradeLabel.number(shown)
  if type(shown) == "number" then
    return math.clamp(math.floor(shown), 1, #LETTERS)
  end
  local text = string.upper(tostring(shown or ""))
  for index, letter in ipairs(LETTERS) do
    if text == letter then return index end
  end
  return 1
end
local Config = { gradeNames = LETTERS, seamHits = 4 }
local Shared = { WaitForChild = function(_, name)
  if name == "Config" then return Config end
  if name == "GradeLabel" then return GradeLabel end
end }
local RS = { WaitForChild = function(_, name) if name == "Shared" then return Shared end end }
game = { GetService = function() return RS end }
local function want(ok, msg)
  if not ok then error(msg, 2) end
end
local function node(grade)
  local attrs = {}
  if grade ~= nil then attrs.Grade = grade end
  return {
    attrs = attrs,
    GetAttribute = function(self, k) return self.attrs[k] end,
    SetAttribute = function(self, k, v) self.attrs[k] = v end,
  }
end
"""

SPEC = r"""
local a = node("ii")
local shownA = OreNodes.dress(a, 1)
want(shownA == "II", "lowercase ii becomes II, got " .. tostring(shownA))
want(a.attrs.Grade == "II", "node wears II, got " .. tostring(a.attrs.Grade))
want(a.attrs.GradeNumber == 2, "grade number is 2")
want(a.attrs.Hits == 4, "hits set")
want(a.attrs.SeamTier == "seam", "seam tier default set")
want(a.attrs.DamageStage == 0, "damage stage starts at 0")

local b = node("III")
local shownB = OreNodes.dress(b, 1)
want(shownB == "III", "III stays III, got " .. tostring(shownB))
want(b.attrs.Grade == "III", "node keeps III")

local c = node(nil)
local shownC = OreNodes.dress(c, 2)
want(shownC == "II", "missing grade gets the index letter II, got " .. tostring(shownC))
want(c.attrs.Grade == "II", "missing grade is written as II")

local d = node("X")
local shownD = OreNodes.dress(d, 1)
want(shownD == "I", "unknown letter falls back to I, got " .. tostring(shownD))
want(d.attrs.Grade == "I", "unknown letter is replaced by I")
print("PASS12 R20 UPPER OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.dress = self.raw[self.raw.index("function OreNodes.dress("):]
        self.dress = self.dress[: self.dress.index("\nend\n") + 5]

    def test_dress_uppercases_a_letter_grade(self) -> None:
        self.assertIn("shown = string.upper(shown)", self.dress)
        self.assertLess(self.dress.index("shown = string.upper(shown)"),
                        self.dress.index("local worked = "))
        self.assertIn('node:SetAttribute("Grade", shown)', self.dress)

    def test_dress_writes_the_normalised_grade_back(self) -> None:
        self.assertIn('if node:GetAttribute("Grade") ~= shown then', self.dress)
        self.assertLess(self.dress.index('if node:GetAttribute("Grade") ~= shown then'),
                        self.dress.index('node:SetAttribute("Grade", shown)'))

    def test_lowercase_grade_is_normalised_headless(self) -> None:
        self.assertIn("shown = string.upper(shown)", self.dress)
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        raw = self.raw.rstrip()
        raw = raw[: raw.rindex("return OreNodes")]
        raw = raw.replace('local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Config"))\n', "")
        raw = raw.replace('local GradeLabel = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("GradeLabel"))\n', "")
        source = SHIM + raw + "\n" + SPEC
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "orenodes12.spec.luau"
            path.write_text(source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PASS12 R20 UPPER OK", run.stdout)


if __name__ == "__main__":
    unittest.main()
