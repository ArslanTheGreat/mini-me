"""Pass 3 round 8: a returning player resumes the guide step saved in their profile."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
GUIDANCE = SRC / "server" / "Guidance.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local Vector3 = {}
Vector3.__index = Vector3
local function vec(x, y, z)
  local v = setmetatable({ X = x or 0, Y = y or 0, Z = z or 0 }, Vector3)
  return v
end
function Vector3.__add(a, b) return vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
Vector3.new = vec
workspace = { FindFirstChild = function() return nil end }
game = { GetService = function(_, name)
  if name == "Players" then return { GetPlayers = function() return {} end } end
  return {}
end }
PROFILES = {}
SAVES = 0
local rawTypeof = typeof
local function typeof(v)
  if type(v) == "table" and v._player then return "Instance" end
  return rawTypeof(v)
end
local saveMock = {
  profile = function(player) return PROFILES[player.UserId] end,
  save = function(player) SAVES += 1 end,
}
script = { Parent = { WaitForChild = function(_, name, timeout)
  if name == "Save" then return saveMock end
  error("no sibling " .. tostring(name))
end } }
function require(mod) return mod end
local function newPlayer(id, name)
  local attrs = {}
  local p = { Name = name, UserId = id, _attrs = attrs, _player = true }
  function p:GetAttribute(key) return attrs[key] end
  function p:SetAttribute(key, value) attrs[key] = value end
  return p
end
"""

SPEC_SAVED = r"""
local p = newPlayer(1, "Returning")
PROFILES[1] = {
  guide = {
    version = 1, step = 5, accepted = false,
    awarded = { [1] = true, [2] = true, [3] = true, [4] = true },
    breaks = 5, stepBreaks = 3, taken = 1, cut = 1, bought = true,
    dark = 0, earned = 5, pulls = 0, kills = 0, lastDust = 0,
    daily = {}, sweepTier = "",
  },
}
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
Guidance.creatureDown(p)
want(p._attrs.Q_Step == 5, "saved step 5 restored, got " .. tostring(p._attrs.Q_Step))
want(p._attrs.Q_Title == "BREAK FIVE ORE SEAMS", "saved title restored, got " .. tostring(p._attrs.Q_Title))
want(p._attrs.Q_Prog == "3 of 5", "saved five-seam progress restored, got " .. tostring(p._attrs.Q_Prog))
want(p._attrs.Q_State == "offer", "saved offer state restored, got " .. tostring(p._attrs.Q_State))
want(p._attrs.Q_Beam == "", "an offered step has no beam")
want(Guidance.accept(p) == true, "returning player can accept the saved offer")
want(p._attrs.Q_State == "step" and p._attrs.Q_Beam == "", "accepted step has no mine beam")
want(SAVES >= 1, "guide progress is saved")
want(PROFILES[1].guide.step == 5 and PROFILES[1].guide.accepted == true, "profile guide updated")
want(PROFILES[1].guide.stepBreaks == 3, "profile keeps the five-seam count")
local done = newPlayer(4, "Finished")
PROFILES[4] = { guide = { version = 1, step = 7, accepted = true, awarded = {}, daily = {} } }
Guidance.creatureDown(done)
want(done._attrs.Q_Step == 7, "finished chain restores step 7")
want(done._attrs.Q_State == "done", "finished chain stays done, got " .. tostring(done._attrs.Q_State))
want(done._attrs.Q_Title == "FIELD WORK IS OPEN", "finished chain shows field work")
print("GUIDE SAVED OK")
"""

SPEC_LEGACY = r"""
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
local old = newPlayer(2, "OldPlayer")
PROFILES[2] = { pick = 2, wallet = { shards = 0, glimmer = 0, lumen = 0 }, cores = {}, cards = { met = { mica = true } } }
Guidance.creatureDown(old)
want(old._attrs.Q_Step == 5, "old save with a bought pick resumes at five seams, got " .. tostring(old._attrs.Q_Step))
want(old._attrs.Q_Title == "BREAK FIVE ORE SEAMS", "old save title follows the step")
want(old._attrs.Q_State == "offer", "old save offer is open")
want(PROFILES[2].guide and PROFILES[2].guide.step == 5, "old save guide is recorded")
want(PROFILES[2].guide.awarded[1] == true and PROFILES[2].guide.awarded[4] == true, "old steps are marked paid")
local fresh = newPlayer(3, "Fresh")
PROFILES[3] = { pick = 1, wallet = { shards = 0, glimmer = 0, lumen = 0 }, cores = {}, cards = { met = { mica = true } } }
Guidance.creatureDown(fresh)
want(fresh._attrs.Q_Step == 1, "brand new player starts at step 1")
want(fresh._attrs.Q_Title == "BREAK THE GLOWING ROCK", "brand new player gets the starter rock")
want(fresh._attrs.Q_State == "step", "brand new player first step is active")
want(PROFILES[3].guide == nil, "brand new player gets no old-save guide stamp")
print("GUIDE LEGACY OK")
"""


class MapPass3Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.src = GUIDANCE.read_text(encoding="utf-8")

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        guidance = self.src
        if guidance.rstrip().endswith("return Guidance"):
            guidance = guidance.rsplit("return Guidance", 1)[0]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "guide.spec.luau"
            path.write_text(SHIM + "\n" + guidance + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_saved_guide_step_restores_for_a_returning_player(self) -> None:
        self.run_headless(SPEC_SAVED, "GUIDE SAVED OK")

    def test_legacy_save_with_progress_skips_finished_steps(self) -> None:
        self.run_headless(SPEC_LEGACY, "GUIDE LEGACY OK")

    def test_guide_persists_plain_fields_and_saves_on_step_changes(self) -> None:
        for phrase in (
            "profile.guide = snapshot(s)",
            "restore(player, profile.guide)",
            "local kind = legacyKind(profile)",
            "profile.guide = snapshot(s)",
            "stash(player, s, true)",
            "Save.save(player)",
            "version = 1,",
            "stepBreaks = s.stepBreaks,",
        ):
            self.assertIn(phrase, self.src, phrase)
        accept = self.src[self.src.index("function Guidance.accept"):self.src.index("-- ---------------------------------------------------------------- the events")]
        advance = self.src[self.src.index("local function advance"):self.src.index("function Guidance.accept")]
        seam = self.src[self.src.index("function Guidance.seamBroke"):self.src.index("function Guidance.coreTaken")]
        self.assertIn("stash(player, s, true)", accept)
        self.assertIn("if moved then", advance)
        self.assertIn("stash(player, s, true)", advance)
        self.assertIn('step.key == "five_seams"', seam)
        self.assertIn("stash(player, s, true)", seam)
        start = self.src[self.src.index("function Guidance.start()"):]
        self.assertIn("state[player] = nil", start, "leaving still clears the in-memory record")


if __name__ == "__main__":
    unittest.main()
