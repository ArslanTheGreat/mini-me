"""Pass 3 round 13: an old save with a core in the bag resumes at CUT THE CORE on rejoin."""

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

SPEC = r"""
-- Old save with a core in the bag: the player already took a core, so the guide must offer CUT THE CORE.
local took = newPlayer(1, "TookCore")
PROFILES[1] = {
  pick = 1,
  wallet = { shards = 255, glimmer = 20, lumen = 0 },
  cores = { { tier = 1, gradeName = "I", fromKind = "tutorial" } },
  cards = { met = { mica = true } },
}
Guidance.creatureDown(took)
want(took._attrs.Q_Step == 3, "core in bag resumes at step 3, got " .. tostring(took._attrs.Q_Step))
want(took._attrs.Q_Title == "CUT THE CORE", "title is cut core, got " .. tostring(took._attrs.Q_Title))
want(took._attrs.Q_Prog == "0 of 1", "cut progress starts at 0 of 1")
want(took._attrs.Q_State == "offer", "cut step is offered")
want(PROFILES[1].guide and PROFILES[1].guide.step == 3, "migrated guide is saved at step 3")
want(PROFILES[1].guide.awarded[1] == true and PROFILES[1].guide.awarded[2] == true, "take step is marked paid")
want(PROFILES[1].guide.awarded[3] == nil, "cut step is not paid yet")

-- Wallet-only old save still resumes at TAKE THE CORE.
local walletOnly = newPlayer(2, "WalletOnly")
PROFILES[2] = {
  pick = 1,
  wallet = { shards = 255, glimmer = 20, lumen = 0 },
  cores = {},
  cards = { met = { mica = true } },
}
Guidance.creatureDown(walletOnly)
want(walletOnly._attrs.Q_Step == 2, "wallet only resumes at step 2, got " .. tostring(walletOnly._attrs.Q_Step))
want(walletOnly._attrs.Q_Title == "TAKE THE CORE", "wallet only title is take core")

-- A bought pick still wins over a core in the bag: the player is past the buy step.
local bought = newPlayer(3, "BoughtPick")
PROFILES[3] = {
  pick = 2,
  wallet = { shards = 0, glimmer = 0, lumen = 0 },
  cores = { { tier = 1, gradeName = "I" } },
  cards = { met = { mica = true } },
}
Guidance.creatureDown(bought)
want(bought._attrs.Q_Step == 5, "bought pick resumes at step 5, got " .. tostring(bought._attrs.Q_Step))
want(bought._attrs.Q_Title == "BREAK FIVE ORE SEAMS", "bought pick title is five ore seams")
print("GUIDE REJOIN CORE OK step=3 wallet=2 pick=5")
"""


class MapPass3Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUIDANCE.read_text(encoding="utf-8")
        self.code = "\n".join(line.split("--", 1)[0] for line in self.raw.splitlines())

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        guidance = self.raw
        if guidance.rstrip().endswith("return Guidance"):
            guidance = guidance.rsplit("return Guidance", 1)[0]
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "guide.spec.luau"
            path.write_text(SHIM + "\n" + guidance + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_legacy_kind_checks_cores_before_wallet(self) -> None:
        legacy = self.code[self.code.index("local function legacyKind"):self.code.index("local function migrate")]
        self.assertIn('if type(profile.cores) == "table" and #profile.cores > 0 then', legacy)
        self.assertIn('return "took"', legacy)
        self.assertLess(legacy.index('return "pick"'), legacy.index('return "took"'))
        self.assertLess(legacy.index('return "took"'), legacy.index('return "played"'))
        migrate = self.code[self.code.index("local function migrate"):self.code.index("local function stash")]
        self.assertIn('elseif kind == "took" then', migrate)
        self.assertIn('local cut = stepIndex("cut_core")', migrate)
        self.assertIn("s.step = cut", migrate)

    def test_old_save_with_a_core_resumes_at_cut_core(self) -> None:
        self.run_headless(SPEC, "GUIDE REJOIN CORE OK step=3 wallet=2 pick=5")

    def test_saved_guide_still_restores_without_migration(self) -> None:
        # A profile that already has profile.guide keeps its saved step even when it also has a core.
        spec = r"""
local p = newPlayer(4, "SavedGuide")
PROFILES[4] = {
  pick = 1,
  wallet = { shards = 255, glimmer = 20, lumen = 0 },
  cores = { { tier = 1, gradeName = "I" } },
  guide = {
    version = 1, step = 5, accepted = false,
    awarded = { [1] = true, [2] = true, [3] = true, [4] = true },
    breaks = 5, stepBreaks = 2, taken = 1, cut = 1, bought = true,
    dark = 0, earned = 5, pulls = 0, kills = 0, lastDust = 0,
    daily = {}, sweepTier = "",
  },
}
Guidance.creatureDown(p)
want(p._attrs.Q_Step == 5, "saved guide step wins, got " .. tostring(p._attrs.Q_Step))
want(p._attrs.Q_Prog == "2 of 5", "saved five-seam count wins")
want(PROFILES[4].guide.step == 5, "saved guide is not migrated")
print("GUIDE SAVED WINS OK")
"""
        self.run_headless(spec, "GUIDE SAVED WINS OK")


if __name__ == "__main__":
    unittest.main()
