"""Pass 3 round 16: the buy guide names 250 Shards + 20 Glimmer and the Stone Pickaxe buy spends both."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
GUIDANCE = SRC / "server" / "Guidance.luau"
SHOP = SRC / "server" / "Shop.luau"
CONFIG = SRC / "shared" / "Config.luau"
LADDER = SRC / "shared" / "PickaxeLadder.luau"
BUY_LINE = "Buy the Stone Pickaxe in SHOP for 250 Shards + 20 Glimmer."


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


GUIDE_SHIM = r"""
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
script = { Parent = { WaitForChild = function(_, name)
  if name == "Save" then return saveMock end
  error("no sibling " .. tostring(name))
end } }
function require(mod) return mod end
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

GUIDE_SPEC = r"""
local attrs = {}
local p = { Name = "Buyer", UserId = 1, _attrs = attrs }
function p:GetAttribute(key) return attrs[key] end
function p:SetAttribute(key, value) attrs[key] = value end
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
Guidance.seamBroke(p, "tutorial")
want(p:GetAttribute("Q_Step") == 4, "buy step stays current before the purchase")
want(p:GetAttribute("Q_Title") == "BUY THE STONE PICKAXE", "buy title stays")
want(p:GetAttribute("Q_Line") == "Buy the Stone Pickaxe in SHOP for 250 Shards + 20 Glimmer.",
  "buy line names both currencies, got " .. tostring(p:GetAttribute("Q_Line")))
print("GUIDE BUY LINE OK")
"""

LADDER_SHIM = r"""
local function proxy()
  local p = {}
  setmetatable(p, {
    __index = function(t, k) local v = proxy(); rawset(t, k, v); return v end,
    __call = function() return proxy() end,
  })
  return p
end
Vector3 = proxy()
CFrame = proxy()
Color3 = proxy()
Enum = proxy()
"""

LADDER_SPEC = r"""
local function loadLadder()
--LADDER--
end
local Ladder = loadLadder()
script = { Parent = { PickaxeLadder = Ladder } }
function require(mod) return mod end
local function loadConfig()
--CONFIG--
end
local Config = loadConfig()
local stone = Ladder.row(2)
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
want(stone.name == "Stone Pickaxe", "second rung is the Stone Pickaxe")
want(stone.price == 250 and stone.glimmer == 20,
  "Stone row must be 250 Shards + 20 Glimmer, got " .. tostring(stone.price) .. "/" .. tostring(stone.glimmer))
want(Config.economy.pickPrice[2].shards == 250 and Config.economy.pickPrice[2].glimmer == 20,
  "economy pick price mirrors the Stone row")
local catalogRow = nil
for _, item in ipairs(Config.outfitters.items) do
  if item.id == "pick_up" then catalogRow = item end
end
want(catalogRow ~= nil, "Config has the pick_up row")
want(catalogRow.price == 250 and catalogRow.glimmer == 20,
  "pick_up row shows 250 Shards + 20 Glimmer, got " .. tostring(catalogRow.price) .. "/" .. tostring(catalogRow.glimmer))
print("SHOP STONE PRICE OK 250/20")
"""

SHOP_SHIM = r"""
local function proxy()
  local p = {}
  setmetatable(p, {
    __index = function(t, k) local v = proxy(); rawset(t, k, v); return v end,
    __call = function() return proxy() end,
  })
  return p
end
Vector3 = proxy()
Color3 = proxy()
Enum = proxy()
local function loadLadder()
--LADDER--
end
local Ladder = loadLadder()
local SAVES = 0
local PROFILES = {}
local saveMock = {
  profile = function(player) return PROFILES[player.UserId] end,
  save = function(player) SAVES += 1 end,
}
local walletMock = {}
local function walletFor(player) return PROFILES[player.UserId].wallet end
function walletMock.ensure(player)
  local w = walletFor(player)
  w.shards = w.shards or 0
  w.glimmer = w.glimmer or 0
  w.lumen = w.lumen or 0
  return w
end
function walletMock.spend(player, kind, amount, why)
  local w = walletFor(player)
  local balance = w[kind] or 0
  if balance < amount then return false, balance end
  w[kind] = balance - amount
  return true, w[kind]
end
function walletMock.add(player, kind, amount, why)
  local w = walletFor(player)
  w[kind] = (w[kind] or 0) + amount
  return true, w[kind]
end
local GradeLabel = { of = function() return "I" end }
local Shared = { WaitForChild = function(_, name)
  if name == "PickaxeLadder" then return Ladder end
  if name == "GradeLabel" then return GradeLabel end
  error("no shared " .. tostring(name))
end }
local ReplicatedStorage = { WaitForChild = function(_, name)
  if name == "Shared" then return Shared end
  error("no replicated " .. tostring(name))
end }
game = { GetService = function(_, name)
  if name == "ReplicatedStorage" then return ReplicatedStorage end
  return {}
end }
script = { Parent = { WaitForChild = function(_, name)
  if name == "Save" then return saveMock end
  if name == "Wallet" then return walletMock end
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

SHOP_SPEC = r"""
local buyer = newPlayer(1, "Buyer")
PROFILES[1] = { pick = 1, wallet = { shards = 255, glimmer = 20, lumen = 0 }, cores = {} }
local res = Shop.buy(buyer, "pick_up")
want(res.ok == true, "buy succeeds when the wallet holds 250 Shards and 20 Glimmer")
want(res.pickAfter == 2 and PROFILES[1].pick == 2 and buyer:GetAttribute("BETA_Pick") == 2,
  "Stone Pickaxe raises pick to 2")
want(PROFILES[1].wallet.shards == 5 and PROFILES[1].wallet.glimmer == 0,
  "buy spends both currencies, got " .. tostring(PROFILES[1].wallet.shards) .. "/" .. tostring(PROFILES[1].wallet.glimmer))
want(SAVES >= 1, "successful buy saves")
local savesAfterBuy = SAVES

local shortGlimmer = newPlayer(2, "NoGlimmer")
PROFILES[2] = { pick = 1, wallet = { shards = 255, glimmer = 19, lumen = 0 }, cores = {} }
local r2 = Shop.buy(shortGlimmer, "pick_up")
want(r2.ok == false, "buy refuses when Glimmer is short")
want(string.find(tostring(r2.line), "not enough glimmer (19 of 20)", 1, true) ~= nil,
  "refusal names Glimmer, got " .. tostring(r2.line))
want(PROFILES[2].pick == 1 and PROFILES[2].wallet.shards == 255 and PROFILES[2].wallet.glimmer == 19,
  "short Glimmer spend leaves the wallet whole")

local shortShards = newPlayer(3, "NoShards")
PROFILES[3] = { pick = 1, wallet = { shards = 249, glimmer = 20, lumen = 0 }, cores = {} }
local r3 = Shop.buy(shortShards, "pick_up")
want(r3.ok == false, "buy refuses when Shards are short")
want(string.find(tostring(r3.line), "not enough shards (249 of 250)", 1, true) ~= nil,
  "refusal names Shards, got " .. tostring(r3.line))
want(PROFILES[3].pick == 1 and PROFILES[3].wallet.shards == 249 and PROFILES[3].wallet.glimmer == 20,
  "short Shards spend leaves the wallet whole")
want(SAVES == savesAfterBuy, "refused buys do not save")
print("SHOP BUY BOTH CURRENCIES OK pick=2 shards=5 glimmer=0 refused=2")
"""


class MapPass3Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.guidance = GUIDANCE.read_text(encoding="utf-8")
        self.shop = SHOP.read_text(encoding="utf-8")
        self.config = CONFIG.read_text(encoding="utf-8")
        self.ladder = LADDER.read_text(encoding="utf-8")

    def run_headless(self, text: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "case.spec.luau"
            path.write_text(text, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_buy_step_line_names_250_shards_and_20_glimmer(self) -> None:
        self.assertIn(f'line = "{BUY_LINE}"', self.guidance)
        guidance = self.guidance
        if guidance.rstrip().endswith("return Guidance"):
            guidance = guidance.rsplit("return Guidance", 1)[0]
        self.run_headless(GUIDE_SHIM + "\n" + guidance + "\n" + GUIDE_SPEC, "GUIDE BUY LINE OK")

    def test_ladder_and_config_offer_stone_at_250_and_20(self) -> None:
        self.assertIn("name = \"Stone Pickaxe\", price = 250, glimmer = 20", self.ladder)
        self.assertIn("local firstPickOffer = PickaxeLadder.row(2)", self.config)
        spec = LADDER_SPEC.replace("--LADDER--", self.ladder).replace("--CONFIG--", self.config)
        self.run_headless(LADDER_SHIM + "\n" + spec, "SHOP STONE PRICE OK 250/20")

    def test_buy_works_only_with_both_currencies(self) -> None:
        shop = self.shop.split("-- The live SHOP panel is FieldBag", 1)[0]
        self.assertIn('if shards < price then', shop)
        self.assertIn('if glimmer < glimmerCost then', shop)
        self.assertIn('Wallet().spend(player, "glimmer", glimmerCost, "shop pick_up glimmer")', shop)
        self.assertIn('Wallet().add(player, "shards", price, "shop pick_up refund")', shop)
        shim = SHOP_SHIM.replace("--LADDER--", self.ladder)
        self.run_headless(shim + "\n" + shop + "\n" + SHOP_SPEC,
                          "SHOP BUY BOTH CURRENCIES OK pick=2 shards=5 glimmer=0 refused=2")


if __name__ == "__main__":
    unittest.main()
