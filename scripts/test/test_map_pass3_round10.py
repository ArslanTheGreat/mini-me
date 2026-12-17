"""Pass 3 round 10: buying the pickaxe completes the guide's buy step without a second accept."""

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

local function signal()
  return {
    handlers = {},
    Connect = function(self, fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end,
    Fire = function(self, ...) for _, fn in ipairs(self.handlers) do fn(...) end end,
  }
end

workspace = { FindFirstChild = function() return nil end }
local attrs = {}
local p = { Name = "Buyer", UserId = 1, _attrs = attrs }
function p:GetAttribute(key) return attrs[key] end
function p:SetAttribute(key, value) attrs[key] = value end

local PlayersMock = {
  list = { p },
  PlayerAdded = signal(),
  PlayerRemoving = signal(),
  GetPlayers = function(self) return self.list end,
}
game = { GetService = function(_, name)
  if name == "Players" then return PlayersMock end
  return {}
end }

local SAVES = 0
local PROFILES = {}
local saveMock = {
  profile = function(player) return PROFILES[player.UserId] end,
  save = function(player) SAVES += 1 end,
}
local deepMock = {
  addDust = function(player, amount)
    local n = (attrs.DW_Shards or 0) + amount
    attrs.DW_Shards = n
    return n
  end,
}
script = { Parent = { WaitForChild = function(_, name, timeout)
  if name == "Save" then return saveMock end
  if name == "DeepWell" then return deepMock end
  error("no sibling " .. tostring(name))
end } }
function require(mod) return mod end

local waits = 0
task = {
  spawn = function(fn) pcall(fn) end,
  wait = function(_seconds)
    waits += 1
    if waits >= 42 then error("stop") end
  end,
  delay = function(_seconds, _fn) end,
}

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SPEC_BUY = r"""
PROFILES[1] = {
  pick = 2,
  wallet = { shards = 255, glimmer = 20, lumen = 0 },
  cores = {},
  cards = { met = { mica = true } },
  guide = {
    version = 1, step = 4, accepted = false,
    awarded = { [1] = true, [2] = true, [3] = true },
    breaks = 3, stepBreaks = 0, taken = 1, cut = 1, bought = false,
    dark = 0, earned = 3, pulls = 0, kills = 0, lastDust = 0,
    daily = {}, sweepTier = "",
  },
}
attrs.BETA_Pick = 2
Guidance.start()
want(p:GetAttribute("Q_Step") == 5, "bought pick advances to step 5, got " .. tostring(p:GetAttribute("Q_Step")))
want(p:GetAttribute("Q_Title") == "BREAK FIVE SEAMS", "next title follows the buy step")
want(p:GetAttribute("Q_Prog") == "0 of 5", "five seams opens at 0 of 5")
want(p:GetAttribute("Q_State") == "offer", "five seams is offered after paying buy step")
want((attrs.DW_Shards or 0) == 25, "buy step paid 25 Shards, got " .. tostring(attrs.DW_Shards))
want(SAVES >= 1, "buy step completion is saved")
want(PROFILES[1].guide.step == 5, "saved guide is at step 5")
want(PROFILES[1].guide.awarded[4] == true, "buy step is marked paid")
want(PROFILES[1].guide.accepted == false, "next step starts unaccepted")
print("GUIDE BUY TICK OK step=5 paid=true saves=" .. tostring(SAVES))
"""

SPEC_SHORT = r"""
PROFILES[1] = {
  pick = 1,
  wallet = { shards = 255, glimmer = 20, lumen = 0 },
  cores = {},
  cards = { met = { mica = true } },
  guide = {
    version = 1, step = 4, accepted = false,
    awarded = { [1] = true, [2] = true, [3] = true },
    breaks = 3, stepBreaks = 0, taken = 1, cut = 1, bought = false,
    dark = 0, earned = 3, pulls = 0, kills = 0, lastDust = 0,
    daily = {}, sweepTier = "",
  },
}
attrs.BETA_Pick = 1
Guidance.start()
want(p:GetAttribute("Q_Step") == 4, "unbought pick stays at step 4, got " .. tostring(p:GetAttribute("Q_Step")))
want(p:GetAttribute("Q_Title") == "BUY THE STONE PICKAXE", "buy title remains")
want(p:GetAttribute("Q_State") == "offer", "buy step remains an offer before purchase")
want(SAVES == 0, "nothing saved before the pickaxe is bought")
want((attrs.DW_Shards or 0) == 0, "no reward before the purchase")
print("GUIDE SHORT TICK OK step=4 offer=true saves=0")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass3Round10(unittest.TestCase):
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

    def test_buy_detection_auto_accepts_only_the_buy_step(self) -> None:
        tick = self.code[self.code.index("local function tick()"):self.code.index("function Guidance.report")]
        for phrase in (
            'local pick = player:GetAttribute("BETA_Pick")',
            "if type(pick) == \"number\" and pick >= 2 then",
            'local boughtStep = STEPS[s.step]',
            'if boughtStep and boughtStep.key == "buy_pick" and not s.accepted then',
            "s.accepted = true",
            "stash(player, s, true)",
        ):
            self.assertIn(phrase, tick, phrase)
        self.assertLess(tick.index("s.accepted = true"), tick.index("advance(player)"))
        self.assertIn('key = "buy_pick"', self.code)
        self.assertIn('line = "Buy the Stone Pickaxe in SHOP for 250 Shards + 20 Glimmer."', self.code)

    def test_bought_pickaxe_completes_open_offer_and_pays_once(self) -> None:
        self.run_headless(SPEC_BUY, "GUIDE BUY TICK OK step=5 paid=true")

    def test_unbought_pickaxe_leaves_the_offer_waiting(self) -> None:
        self.run_headless(SPEC_SHORT, "GUIDE SHORT TICK OK step=4 offer=true saves=0")


if __name__ == "__main__":
    unittest.main()
