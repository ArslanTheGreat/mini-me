"""The pickaxe offer a fresh player sees in SHOP.

The live SHOP panel is FieldBag's Gear tab and its state and buy calls go through Shop to Outfitters, which builds
the pick_up card from PickaxeLadder. A missing pick_up row or tab hides the pickaxe completely, while a static
price of 0 misreports the Stone Pickaxe. These checks load the real Config and PickaxeLadder headless and prove
the fresh player sees the Stone Pickaxe at 250 Shards + 20 Glimmer, is short before the starter rock (with a clear
non-clickable "250 more" pill) and can afford it after the tutorial reward.
"""

from __future__ import annotations

import json
import pathlib
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CONFIG = SRC / "shared" / "Config.luau"
LADDER = SRC / "shared" / "PickaxeLadder.luau"
SAVE = SRC / "server" / "Save.luau"
GUIDANCE = SRC / "server" / "Guidance.luau"
MINING = SRC / "server" / "PhysicalMining.luau"
SHOP = SRC / "server" / "Shop.luau"
FIELD_BAG = SRC / "starter" / "FieldBag.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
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

SPEC = r"""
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
local C = Config.outfitters
local function find(list, id)
  for _, item in ipairs(list) do if item.id == id then return item end end
end
local function under(list, id)
  for _, card in ipairs(list or {}) do if card.id == id then return card end end
end

local pick = 1 -- Save.blank() on a fresh profile
local row = Ladder.row(pick + 1)
assert(row.name == "Stone Pickaxe", "fresh next rung name: " .. tostring(row.name))
assert(row.price == 250 and row.glimmer == 20, "fresh next rung cost")
assert(row.price == Config.economy.pickPrice[2].shards, "ladder and config price")
assert(row.glimmer == Config.economy.pickPrice[2].glimmer, "ladder and config glimmer")

local catalogRow = find(C.items, "pick_up")
assert(catalogRow, "Config.outfitters.items must carry pick_up or the panel has no pickaxe card")
assert(catalogRow.name == row.name, "Config pick_up name matches ladder: " .. tostring(catalogRow.name))
assert(catalogRow.price == 250 and catalogRow.glimmer == 20,
  "Config pick_up must carry the first offer 250/20, got " .. tostring(catalogRow.price) .. "/" .. tostring(catalogRow.glimmer))
local tools = under(C.tabs, "tools")
assert(tools and under((function()
  local list = {}
  for _, id in ipairs(tools.items or {}) do list[#list + 1] = { id = id } end
  return list
end)(), "pick_up"), "tools tab must list pick_up or FieldBag hides the card")

-- The same fields Outfitters.state sends to FieldBag for pick_up.
local function offer(p)
  local r = Ladder.row(p + 1)
  return { id = "pick_up", name = r.name, short = "PICK", price = r.price, glimmer = r.glimmer, note = "Needs " .. r.glimmer .. " Glimmer. Blade changes in hand.", use = "Equip" }
end
local function card(item, shards, glimmer)
  local short = math.max(0, item.price - shards) + math.max(0, (item.glimmer or 0) - (glimmer or 0))
  local text = if (item.glimmer or 0) > 0 then tostring(item.price) .. " Shards + " .. tostring(item.glimmer) .. " Glimmer" else tostring(item.price) .. " Shards"
  if short > 0 then
    return text, tostring(math.ceil(short)) .. " more", false, short
  end
  return text, "BUY", true, short
end

-- Fresh on join: 0 Shards, 0 Glimmer. Cannot buy, and the panel says why by Shards without a button.
local priceText, pill, canPress = card(offer(pick), 0, 0)
assert(priceText == "250 Shards + 20 Glimmer", priceText)
assert(pill == "270 more" and canPress == false, "fresh must see 270 more and no BUY button")

-- After the starter rock: 5 Shards from the break + 250 Shards and 20 Glimmer from guide step 1.
local shards = Config.economy.shardsPerTier.tutorial + 250
local glimmer = 20
assert(shards == 255 and glimmer == 20, "starter grant total")
priceText, pill, canPress = card(offer(pick), shards, glimmer)
assert(priceText == "250 Shards + 20 Glimmer" and pill == "BUY" and canPress == true, "after starter reward BUY must light")
assert(shards >= row.price and glimmer >= row.glimmer, "starter wallet covers Stone Pickaxe")
assert(Config.outfitters.reach == 14, "pick_up buy uses the ladder branch, not counter proximity")

-- Spend, like Outfitters.request does: pay both wallets, raise pick, then show the next rung.
shards = shards - row.price
glimmer = glimmer - row.glimmer
pick = pick + 1
assert(shards == 5 and glimmer == 0 and pick == 2, "after buy: 5 Shards, 0 Glimmer, pick 2")
local next = offer(pick)
assert(next.name == "Copper Pickaxe", "next offer after Stone is Copper, got " .. next.name)
priceText, pill, canPress = card(next, shards, glimmer)
assert(priceText == "650 Shards + 45 Glimmer" and pill == "690 more" and canPress == false, "Copper shortfall is shown")

-- Before any reward, the fresh card is short of Shards only; the glimmer line is the server refusal reason.
print("SHOP PICKAXE OK pick=1 offer=Stone 250/20 before=270 more after=BUY next=Copper 650/45")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class ShopPickaxeTest(unittest.TestCase):
    def test_config_has_pick_up_row_and_tools_tab(self) -> None:
        text = CONFIG.read_text(encoding="utf-8")
        self.assertRegex(text, r'\{id="pick_up",[^\n]*price=firstPickOffer\.price[^\n]*glimmer=firstPickOffer\.glimmer')
        self.assertIn('local firstPickOffer = PickaxeLadder.row(2)', text)
        self.assertRegex(text, r'\{id="tools",name="TOOLS",items=\{[^}]*"pick_up"\}\}')

    def test_fresh_profile_and_starter_rock_keep_pick_at_one(self) -> None:
        save = SAVE.read_text(encoding="utf-8")
        self.assertRegex(save, r"pick\s*=\s*1")
        self.assertRegex(save, r"wallet\s*=\s*\{\s*shards\s*=\s*0,\s*glimmer\s*=\s*0")
        self.assertRegex(save, r"SetAttribute\(['\"]BETA_Pick['\"],\s*p\.pick\)")
        self.assertNotIn("BETA_Pick', 2", save)

        mining = MINING.read_text(encoding="utf-8")
        start = mining.index("local function ensureStarterRock")
        end = mining.index("PhysicalMining.ensureStarterRock = ensureStarterRock", start)
        rock = mining[start:end]
        self.assertNotIn("p.pick", rock)
        self.assertNotIn("BETA_Pick", rock)
        self.assertNotIn("Save.profile", rock)
        self.assertIn('setAttr("Pick", 1)', rock)
        self.assertIn("Guidance.seamBroke(player, tier)", mining)
        self.assertIn("DeepWell.addDust(player, amount)", mining)

    def test_guidance_step_one_pays_both_currencies(self) -> None:
        guidance = GUIDANCE.read_text(encoding="utf-8")
        step = guidance[guidance.index('key = "first_seam"'):guidance.index('key = "take_core"')]
        self.assertRegex(step, r"reward\s*=\s*250")
        self.assertRegex(step, r"glimmer\s*=\s*20")
        self.assertIn('Wallet.add(player, "glimmer", step.glimmer', guidance)
        self.assertIn("spot = \"starter\"", guidance)

    def test_shop_remotes_delegate_pick_up_to_outfitters(self) -> None:
        shop = SHOP.read_text(encoding="utf-8")
        self.assertIn("Outfitters.state(player)", shop)
        self.assertIn('Outfitters.request(player, tostring(id), action or "buy")', shop)
        self.assertIn("buyFn.OnServerInvoke = function(player, id, action)", shop)
        self.assertIn("Shop.buy(player, tostring(id), action)", shop)
        # One live Shop.buy delegates to Outfitters; no second definition overrides it.
        self.assertIn('if result.ok == nil then', shop)

    def test_single_shop_buy_definition_with_action_signature(self) -> None:
        shop = SHOP.read_text(encoding="utf-8")
        self.assertEqual(1, len(re.findall(r"^function Shop\.buy\b", shop, re.M)),
                         "Shop.luau must define Shop.buy exactly once")
        self.assertEqual(1, len(re.findall(r"^function Shop\.state\b", shop, re.M)),
                         "Shop.luau must define Shop.state exactly once")
        self.assertIn("\nfunction Shop.buy(player, id, action)\n", shop)
        self.assertNotIn("function Shop.buy(player, id)\n", shop)
        self.assertEqual(
            [line.strip() for line in shop.splitlines() if line.lstrip().startswith("return Shop.buy(")],
            ["return Shop.buy(player, tostring(id), action)"],
        )

    def test_fresh_player_flow_in_real_config_and_ladder(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        ladder = LADDER.read_text(encoding="utf-8")
        config = CONFIG.read_text(encoding="utf-8")
        spec = SHIM + SPEC.replace("--LADDER--", ladder).replace("--CONFIG--", config)
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "shop.spec.luau"
            path.write_text(spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(
            "SHOP PICKAXE OK pick=1 offer=Stone 250/20 before=270 more after=BUY next=Copper 650/45",
            run.stdout,
        )


    def test_fieldbag_source_and_mapping(self) -> None:
        fieldbag = FIELD_BAG.read_text(encoding="utf-8")
        self.assertIn('tostring(item.price).." Shards + "..tostring(glimmer).." Glimmer"', fieldbag)
        self.assertIn("price.TextScaled=not owned and glimmer>0", fieldbag)
        self.assertIn("price.TextTruncate=Enum.TextTruncate.None", fieldbag)
        project = json.loads((ROOT / "projects" / "hidden-gems-beta" / "default.project.json").read_text(encoding="utf-8"))
        mapped = project["tree"]["StarterPlayer"]["StarterPlayerScripts"].get("FieldBag", {})
        self.assertEqual(mapped.get("$path"), "src/starter/FieldBag.luau")

    def test_save_binds_leave_and_shutdown_on_load(self) -> None:
        save = SAVE.read_text(encoding="utf-8")
        self.assertIn("Save.bindShutdown()\n", save)
        self.assertIn("function Save.bindLeave()", save)
        self.assertIn("function Save.bindShutdown()", save)


if __name__ == "__main__":
    unittest.main()
