"""Pass 3 round 16: the buy guide names 250 Shards + 20 Glimmer and the single live Shop wrapper keeps that offer."""

from __future__ import annotations

import pathlib
import re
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
function walletMock.balance(player, kind)
  local w = walletFor(player)
  return w[kind] or 0
end
local OUTFITTER_CALLS = {}
local OUTFITTER_STATE = nil
local OUTFITTER_REPLY = nil
local outfittersMock = {
  state = function(player) return OUTFITTER_STATE end,
  request = function(player, id, action)
    table.insert(OUTFITTER_CALLS, { tostring(id), tostring(action) })
    return OUTFITTER_REPLY
  end,
}
local growthMock = {
  upgrade = function(profile, id) return false, "not used" end,
  screen = function(profile) return { held = 0, gemkin = {} } end,
}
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
script = { Parent = {
  WaitForChild = function(_, name)
    if name == "Save" then return saveMock end
    if name == "Wallet" then return walletMock end
    error("no sibling " .. tostring(name))
  end,
  Parent = { WaitForChild = function(_, name)
    if name == "Outfitters" then return outfittersMock end
    if name == "GemGrowth" then return growthMock end
    error("no parent sibling " .. tostring(name))
  end },
} }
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
local function shopState(pick)
  local row = Ladder.row(pick + 1)
  return {
    pick = pick,
    owned = {},
    items = {
      { id = "pick_up", name = row.name, price = row.price, glimmer = row.glimmer },
    },
  }
end
OUTFITTER_STATE = shopState(1)
PROFILES[1] = { pick = 1, wallet = { shards = 255, glimmer = 20, lumen = 0 }, cores = {} }
local s0 = Shop.state(buyer)
want(s0.items[1].name == "Stone Pickaxe" and s0.items[1].price == 250 and s0.items[1].glimmer == 20,
  "state keeps the Stone Pickaxe 250/20 row")
want(s0.items[1].canBuy == true, "255 Shards + 20 Glimmer can buy the Stone Pickaxe")

PROFILES[1].wallet.shards = 249
want(Shop.state(buyer).items[1].canBuy == false, "249 Shards cannot buy the Stone Pickaxe")
PROFILES[1].wallet.shards = 255
PROFILES[1].wallet.glimmer = 19
want(Shop.state(buyer).items[1].canBuy == false, "19 Glimmer cannot buy the Stone Pickaxe")

PROFILES[1].wallet.glimmer = 20
OUTFITTER_REPLY = { ok = true, line = "bought Stone Pickaxe", pickAfter = 2 }
local res = Shop.buy(buyer, "pick_up")
want(res.ok == true and res.pickAfter == 2, "buy returns the Outfitters answer")
want(#OUTFITTER_CALLS == 1 and OUTFITTER_CALLS[1][1] == "pick_up" and OUTFITTER_CALLS[1][2] == "buy",
  "buy passes pick_up and the default action buy to Outfitters")

Shop.buy(buyer, "pick_up", "equip")
want(OUTFITTER_CALLS[2][2] == "equip", "buy passes an explicit action to Outfitters")

OUTFITTER_REPLY = { items = {}, owned = {} }
want(Shop.buy(buyer, "pick_up", "buy").ok == true, "ok is filled when items and owned are present")
OUTFITTER_REPLY = { line = "no" }
want(Shop.buy(buyer, "pick_up", "buy").ok == false, "ok is false when items and owned are absent")
OUTFITTER_REPLY = nil
local retry = Shop.buy(buyer, "pick_up", "buy")
want(retry.ok == false and retry.line == "Try again in a moment", "non-table reply becomes a retry refusal")
print("SHOP WRAPPER OK stone=250/20 canbuy=255/20 buy=pick_up:buy action=equip retry=1")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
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
        self.assertEqual(1, len(re.findall(r"^function Shop\.buy\b", self.shop, re.M)),
                         "Shop.luau must define Shop.buy once")
        self.assertNotIn('Wallet().spend(player, "glimmer", glimmerCost', self.shop,
                         "the old duplicate Shop.buy direct-spend path is gone")
        running = self.shop
        if running.rstrip().endswith("return Shop"):
            running = running.rsplit("return Shop", 1)[0]
        shim = SHOP_SHIM.replace("--LADDER--", self.ladder)
        self.run_headless(shim + "\n" + running + "\n" + SHOP_SPEC,
                          "SHOP WRAPPER OK stone=250/20 canbuy=255/20 buy=pick_up:buy action=equip retry=1")


if __name__ == "__main__":
    unittest.main()
