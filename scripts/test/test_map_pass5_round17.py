"""Pass 5 round 17: old saves with string-keyed cores still resume at CUT THE CORE."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDANCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local Vector3 = {}
Vector3.__index = Vector3
local function vec(x, y, z)
  return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0 }, Vector3)
end
function Vector3.__add(a, b) return vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
Vector3.new = vec
workspace = { FindFirstChild = function() return nil end }
game = { GetService = function(_, name)
  if name == "Players" then return { GetPlayers = function() return {} end } end
  return {}
end }
PROFILES = {}
local saveMock = {
  profile = function(player) return PROFILES[player.UserId] end,
  save = function(player) end,
}
script = { Parent = { WaitForChild = function(_, name, timeout)
  if name == "Save" then return saveMock end
  error("no sibling " .. tostring(name))
end } }
function require(mod) return mod end
local function newPlayer(id, name)
  local attrs = {}
  local p = { Name = name, UserId = id, _attrs = attrs }
  function p:GetAttribute(key) return attrs[key] end
  function p:SetAttribute(key, value) attrs[key] = value end
  return p
end
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
local Guidance = (function()
__GUIDE_SOURCE__
end)()
"""

SPEC_STRING_CORES = r"""
local p = newPlayer(1, "StringCores")
PROFILES[1] = {
  pick = 1,
  wallet = { shards = 0, glimmer = 0, lumen = 0 },
  cores = { ["core:one"] = { tier = 1, gradeName = "I", fromKind = "tutorial" } },
  cards = { met = { mica = true } },
}
Guidance.creatureDown(p)
want(p._attrs.Q_Step == 3, "string-keyed old save resumes at step 3, got " .. tostring(p._attrs.Q_Step))
want(p._attrs.Q_Title == "CUT THE CORE", "title is CUT THE CORE, got " .. tostring(p._attrs.Q_Title))
want(p._attrs.Q_Prog == "0 of 1", "cut progress starts at 0 of 1")
want(p._attrs.Q_State == "offer", "cut step is offered")
want(PROFILES[1].guide and PROFILES[1].guide.step == 3, "migrated guide is saved at step 3")
want(PROFILES[1].guide.awarded[1] == true and PROFILES[1].guide.awarded[2] == true, "take step is marked paid")
want(PROFILES[1].guide.awarded[3] == nil, "cut step is not paid yet")
print("PASS5 R17 STRING CORES OK")
"""

SPEC_NUMERIC_AND_EMPTY = r"""
local arraySave = newPlayer(2, "ArrayCores")
PROFILES[2] = {
  pick = 1,
  wallet = { shards = 255, glimmer = 20, lumen = 0 },
  cores = { { tier = 1, gradeName = "I", fromKind = "tutorial" } },
  cards = { met = { mica = true } },
}
Guidance.creatureDown(arraySave)
want(arraySave._attrs.Q_Step == 3, "array old save still resumes at step 3")

local emptySave = newPlayer(3, "NoCores")
PROFILES[3] = {
  pick = 1,
  wallet = { shards = 255, glimmer = 20, lumen = 0 },
  cores = {},
  cards = { met = { mica = true } },
}
Guidance.creatureDown(emptySave)
want(emptySave._attrs.Q_Step == 2, "empty cores wallet-only save resumes at step 2")
want(emptySave._attrs.Q_Title == "TAKE THE CORE", "empty cores title is TAKE THE CORE")
print("PASS5 R17 NUMERIC EMPTY OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUIDANCE.read_text(encoding="utf-8")
        self.code = "\n".join(line.split("--", 1)[0] for line in self.raw.splitlines())

    def test_legacy_kind_counts_string_keys_as_well_as_array_entries(self) -> None:
        legacy = self.code[self.code.index("local function legacyKind"):self.code.index("local function migrate")]
        self.assertIn('if type(profile.cores) == "table" and #profile.cores > 0 then', legacy)
        self.assertIn("for _ in pairs(profile.cores) do", legacy)
        self.assertIn('return "took"', legacy)
        self.assertLess(legacy.index('return "pick"'), legacy.index("for _ in pairs(profile.cores) do"))
        self.assertLess(legacy.index("for _ in pairs(profile.cores) do"), legacy.index('return "played"'))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__GUIDE_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "guide.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_string_keyed_old_save_resumes_at_cut_core(self) -> None:
        self.run_headless(SPEC_STRING_CORES, "PASS5 R17 STRING CORES OK")

    def test_array_cores_and_empty_cores_keep_their_old_steps(self) -> None:
        self.run_headless(SPEC_NUMERIC_AND_EMPTY, "PASS5 R17 NUMERIC EMPTY OK")


if __name__ == "__main__":
    unittest.main()
