"""Pass 3 round 14: earning and spending in one session keeps the Deep Well Shards chip in step."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
WALLET = SRC / "server" / "Wallet.luau"
LOGIC = SRC / "shared" / "WalletLogic.luau"
MINING = SRC / "server" / "PhysicalMining.luau"
SHOP = SRC / "server" / "Shop.luau"
DEEPWELL_CLIENT = SRC / "client" / "DeepWellClient.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local function signal()
  return { Connect = function() return { Disconnect = function() end } end }
end
local PlayersMock = {
  GetPlayers = function() return {} end,
  PlayerAdded = signal(),
  PlayerRemoving = signal(),
}
local ReplicatedStorage = {
  WaitForChild = function(_, name)
    if name == "Shared" then
      return { WaitForChild = function(_, inner)
        if inner == "WalletLogic" then return Logic end
        error("no shared " .. tostring(inner))
      end }
    end
    error("no replicated " .. tostring(name))
  end,
}
game = { GetService = function(_, name)
  if name == "Players" then return PlayersMock end
  if name == "ReplicatedStorage" then return ReplicatedStorage end
  return {}
end }
local PROFILE = { wallet = { shards = 0, glimmer = 0, lumen = 0 }, shards = 0, dust = 0 }
local PUSHES = 0
local saveMock = {
  profile = function(player) return PROFILE end,
  push = function(player)
    PUSHES += 1
    player:SetAttribute("W_Shards", PROFILE.wallet.shards)
    player:SetAttribute("W_Glimmer", PROFILE.wallet.glimmer)
    player:SetAttribute("W_Lumen", PROFILE.wallet.lumen)
    player:SetAttribute("BETA_Shards", PROFILE.wallet.shards)
  end,
}
script = { Parent = { WaitForChild = function(_, name)
  if name == "Save" then return saveMock end
  error("no sibling " .. tostring(name))
end } }
function require(mod) return mod end
local attrs = {}
local player = { Name = "WalletTester", UserId = 1, _class = "Player" }
function player:IsA(class) return class == "Player" end
local rawTypeof = typeof
typeof = function(v) if type(v) == "table" and v._class then return "Instance" end return rawTypeof(v) end
function player:GetAttribute(key) return attrs[key] end
function player:SetAttribute(key, value) attrs[key] = value end
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SPEC = r"""
local okAdd, afterAdd = Wallet.add(player, "shards", 38, "cut Tier 1 core (I)")
want(okAdd and afterAdd == 38, "cut adds 38 Shards")
want(attrs.W_Shards == 38, "wallet HUD Shards follows the cut")
want(attrs.BETA_Shards == 38, "bag Shards follows the cut")
want(attrs.DW_Shards == 38, "Deep Well Shards chip follows the cut, got " .. tostring(attrs.DW_Shards))
want(PROFILE.wallet.shards == 38 and PROFILE.shards == 38 and PROFILE.dust == 38, "profile wallet follows the cut")

local okTopUp = Wallet.add(player, "shards", 12, "second cut")
want(okTopUp and attrs.DW_Shards == 50, "second earn reaches 50 on the Deep Well chip")
local okSpend, afterSpend = Wallet.spend(player, "shards", 50, "deepwell pull")
want(okSpend and afterSpend == 0, "spend 50 leaves 0")
want(attrs.W_Shards == 0 and attrs.BETA_Shards == 0 and attrs.DW_Shards == 0, "all Shards displays follow the spend")

local okGlimmer = Wallet.add(player, "glimmer", 20, "guide step 1")
want(okGlimmer and attrs.W_Glimmer == 20, "Glimmer updates its own chip")
want(attrs.DW_Shards == 0, "Glimmer does not change the Shards chip")

local okRefused, refusedBalance = Wallet.spend(player, "shards", 50, "deepwell pull")
want(not okRefused and refusedBalance == 0, "empty wallet refuses the spend")
want(attrs.W_Shards == 0 and attrs.BETA_Shards == 0 and attrs.DW_Shards == 0, "refused spend leaves every Shards display at 0")
want(PUSHES >= 5, "each wallet move pushes the HUD")
print("WALLET SHARDS DISPLAY OK add=38 topup=50 spend=0 glimmer=20")
"""


class MapPass3Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.wallet = WALLET.read_text(encoding="utf-8")
        self.logic = LOGIC.read_text(encoding="utf-8")
        self.mining = MINING.read_text(encoding="utf-8")
        self.shop = SHOP.read_text(encoding="utf-8")
        self.deepwell_client = DEEPWELL_CLIENT.read_text(encoding="utf-8")

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        logic = self.logic
        if logic.rstrip().endswith("return WalletLogic"):
            logic = logic.rsplit("return WalletLogic", 1)[0]
        wallet = self.wallet
        if wallet.rstrip().endswith("return Wallet"):
            wallet = wallet.rsplit("return Wallet", 1)[0]
        wrapped_logic = "Logic = (function()\n" + logic + "\nreturn WalletLogic\nend)()\n"
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "wallet.spec.luau"
            path.write_text(SHIM + "\n" + wrapped_logic + "\n" + wallet + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_wallet_push_publishes_dw_shards_and_the_chip_reads_it(self) -> None:
        push = self.wallet[self.wallet.index("function Wallet.push"):self.wallet.index("function Wallet.start")]
        self.assertIn('player:SetAttribute("DW_Shards", wallet.shards)', push)
        self.assertIn('player:SetAttribute("BETA_Shards", wallet.shards)', push)
        self.assertIn('player:SetAttribute(ATTR[kind], wallet[kind])', push)
        self.assertIn('player:GetAttributeChangedSignal("DW_Shards"):Connect', self.deepwell_client)
        self.assertIn('balanceLabel.Text = string.format("SHARDS %d", d)', self.deepwell_client)
        # The cut goes through Wallet; the live shop reads WalletMod balances and delegates the buy to Outfitters.
        self.assertIn('Wallet.add(player, "shards", shards, "cut "', self.mining)
        self.assertIn('WalletMod.balance(player, "shards")', self.shop)
        self.assertIn('Outfitters.request(player, tostring(id), action or "buy")', self.shop)

    def test_earn_then_spend_updates_every_shards_display(self) -> None:
        self.run_headless(SPEC, "WALLET SHARDS DISPLAY OK add=38 topup=50 spend=0 glimmer=20")

    def test_wallet_push_keeps_the_other_currencies_in_step(self) -> None:
        push = self.wallet[self.wallet.index("function Wallet.push"):self.wallet.index("function Wallet.start")]
        for phrase in (
            "for _, kind in ipairs(Logic.KINDS) do",
            'local ATTR = { shards = "W_Shards", glimmer = "W_Glimmer", lumen = "W_Lumen" }',
            "p.shards = wallet.shards",
            "p.dust = wallet.shards",
            "SaveMod.push(player)",
        ):
            self.assertIn(phrase, self.wallet if phrase.startswith("local ATTR") else push, phrase)
        self.assertIn('player:SetAttribute("DW_Shards", wallet.shards)', push)


if __name__ == "__main__":
    unittest.main()
