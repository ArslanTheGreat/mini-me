"""Pickaxe progression job (TEST ONLY): prices, tier speed, tier gates, bare hand, parity.

Runs the real `PhysicalMining.strike` headless with the real Config, PickaxeLadder, PickaxeHit and
PickaxeJuice modules when a luau binary is present. Source checks cover the ladder curve, the
VillageCavern and SeamRush tier gates, MiningService's prompt gate and the BETA/map copies.
"""
from __future__ import annotations

import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
SHARED = BETA / "shared"
SERVER = BETA / "server"
LADDER = SHARED / "PickaxeLadder.luau"
JUICE = SHARED / "PickaxeJuice.luau"
MINING = SERVER / "PhysicalMining.luau"
MINSERVICE = SERVER / "MiningService.luau"
CAVERN = SERVER / "VillageCavern.luau"
MAP_CAVERN = MAP / "Server" / "VillageCavern.luau"
RUSH = SERVER / "SeamRush.luau"
CONFIG = SHARED / "Config.luau"

ROW = re.compile(
    r'\{ key = "(\w+)", name = "([^"]+)", price = (\d+), glimmer = (\d+), speed = ([\d.]+), '
    r'gap = ([\d.]+), glow = \{ (\d+), (\d+), (\d+) \}, borrow = "(\w+)" \}'
)


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def rows() -> list[dict]:
    out = []
    for m in ROW.finditer(text(LADDER)):
        key, name, price, glimmer, speed, gap, r, g, b, borrow = m.groups()
        out.append({"key": key, "name": name, "price": int(price), "glimmer": int(glimmer),
                    "speed": float(speed), "gap": float(gap), "borrow": borrow})
    return out


def _bare_module():
    path = Path(__file__).with_name("test_bare_hands.py")
    spec = importlib.util.spec_from_file_location("_progression_bare_hands", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_BARE = _bare_module()


def _run_mining(body: str) -> str:
    prefix = _BARE.SPEC.split('local Mining = require("./Harness")')[0]
    script = (
        prefix
        + 'HG.SERVICES.CollectionService = { AddTag = function() end }\n'
        + 'local Mining = require("./Harness")\n'
        + r'''
local aim = Vector3.new(0, 0, -1)
local bad = 0
local function want(ok, what)
    if not ok then bad += 1; print("BAD " .. what) end
end
local function setTier(player, tier)
    for _, child in ipairs(player.Character:GetChildren()) do
        if child.ClassName == "Tool" then child:SetAttribute("Tier", tier) end
    end
end
local function clicksToBreak(tierKey, needed)
    local seam = makeSeam("Seam_prog_" .. tierKey .. "_" .. needed, needed, 1)
    HG.FOLDERS = { makeFolder(seam) }
    local p = makePlayer("Prog_" .. tierKey, 1, true)
    setTier(p, tierKey)
    local clicks = 0
    for i = 1, 40 do
        if (seam:GetAttribute("MineStr") or 0) >= needed then break end
        HG.CLOCK = 100 + i * 2
        if not Mining.strike(p, aim) then break end
        clicks += 1
    end
    return clicks
end
'''
        + body
        + '\nassert(bad == 0, "pickaxe progression checks failed, BAD=" .. tostring(bad))\n'
    )
    return _BARE._run_luau_spec(script)


class LadderCurveTest(unittest.TestCase):
    def test_stone_stays_250_shards_and_20_glimmer(self) -> None:
        stone = next(row for row in rows() if row["key"] == "stone")
        self.assertEqual(250, stone["price"])
        self.assertEqual(20, stone["glimmer"])
        self.assertEqual("Stone Pickaxe", stone["name"])

    def test_no_flat_cost_and_no_silly_jump(self) -> None:
        ladder = rows()
        self.assertEqual(8, len(ladder))
        prices = [row["price"] for row in ladder]
        glimmer = [row["glimmer"] for row in ladder]
        self.assertEqual(0, prices[0])
        self.assertEqual(0, glimmer[0])
        for before, after in zip(prices, prices[1:]):
            self.assertLess(before, after)
        for before, after in zip(glimmer, glimmer[1:]):
            self.assertLess(before, after)
        shard_ratios = [b / a for a, b in zip(prices[1:], prices[2:])]
        glimmer_ratios = [b / a for a, b in zip(glimmer[1:], glimmer[2:])]
        for ratio in shard_ratios:
            self.assertTrue(2.0 <= ratio <= 3.0, f"Shards per rung must be 2x to 3x, got {ratio:.2f}")
        for ratio in glimmer_ratios:
            self.assertTrue(2.0 <= ratio <= 3.0, f"Glimmer per rung must be 2x to 3x, got {ratio:.2f}")
        # The rare end is gated by Glimmer, which comes only from cut seam cores.
        self.assertGreater(glimmer_ratios[-1], shard_ratios[-1], "top rung climbs faster in Glimmer")
        self.assertGreater(glimmer_ratios[-2], shard_ratios[-2], "Obsidian climbs faster in Glimmer")
        self.assertGreater(ladder[-1]["price"], ladder[-2]["price"] * 2.0)
        self.assertGreater(ladder[-1]["glimmer"], ladder[-2]["glimmer"] * 2.0)

    def test_price_readers_still_read_the_ladder(self) -> None:
        config = text(CONFIG)
        self.assertIn("Config.economy", config)
        self.assertIn("PickaxeLadder.prices()", config)
        self.assertIn("firstPickOffer = PickaxeLadder.row(2)", config)
        juice = text(JUICE)
        self.assertIn("if p >= 2 and h > 0 and h % 3 == 0 then", juice)
        self.assertIn("if p >= 3 and h > 0 then", juice)


class TierGateSourceTest(unittest.TestCase):
    def test_cavern_tiers_raise_the_pick_floor(self) -> None:
        for path in (CAVERN, MAP_CAVERN):
            src = text(path)
            for tier_id, need in (("timber", 1), ("dark", 2), ("vault", 3)):
                block = re.search(r'id = "%s".*?gradeBand = \{ \d+, \d+ \},' % tier_id, src, re.S)
                self.assertIsNotNone(block, f"{path.name}: missing {tier_id}")
                pick = re.search(r"\bpick = (\d+),", block.group(0))
                self.assertIsNotNone(pick, f"{path.name}: {tier_id} has no pick")
                self.assertEqual(need, int(pick.group(1)), f"{path.name}: {tier_id} pick floor")
        # The map-only place guard stays map-only.
        self.assertNotIn("HG_Beta_PlaceInfo", text(CAVERN))
        self.assertIn("HG_Beta_PlaceInfo", text(MAP_CAVERN))

    def test_rush_seams_carry_the_matching_pick_floor(self) -> None:
        self.assertIn("SeamRush.PICK = { timber = 1, dark = 2, vault = 3, village = 1 }", text(RUSH))
        self.assertIn('model:SetAttribute("Pick", SeamRush.PICK[tierId] or 1)', text(RUSH))
        self.assertEqual(RUSH.read_bytes(), (MAP / "Server" / "SeamRush.luau").read_bytes())

    def test_both_strike_and_prompt_raise_need_from_tier_and_grade(self) -> None:
        for path, attr_call in ((MINING, 'seam:GetAttribute("SeamTier")'),
                                (MINSERVICE, "model:GetAttribute('SeamTier')")):
            src = text(path)
            self.assertIn(attr_call, src, path.name)
            self.assertIn('== "vault" then 3' if path == MINING else "== 'vault' then 3", src, path.name)
            self.assertIn('== "dark" then 2' if path == MINING else "== 'dark' then 2", src, path.name)
            self.assertIn("Config.economy.pickByGrade", src, path.name)
            self.assertIn("need = math.max(need, tierNeed)", src, path.name)
            self.assertIn("need = math.max(need, math.floor(gradeNeed))", src, path.name)
        for name, map_folder in (("PhysicalMining.luau", "Server"), ("MiningService.luau", "Server")):
            beta = BETA / "server" / name
            self.assertEqual(beta.read_bytes(), (MAP / map_folder / name).read_bytes(),
                             f"{name} BETA and map copies must stay byte-identical")

    def test_bare_hand_refusal_precedes_every_effect(self) -> None:
        mining = text(MINING)
        strike = mining[mining.index("function PhysicalMining.strike"):]
        refusal = strike.index('return refuse(player, "a bare hand cannot cut a seam; hold a pickaxe")')
        for effect in ('player:SetAttribute("Mine_SwingAt"', 'seam:SetAttribute("MineStr"'):
            at = strike.find(effect)
            if at != -1:
                self.assertLess(refusal, at, effect)
        self.assertIn("if not hasPickaxe then", strike[:refusal])

    def test_shared_and_server_changed_pairs_are_byte_identical(self) -> None:
        pairs = [
            (LADDER, MAP / "Shared" / "PickaxeLadder.luau"),
            (JUICE, MAP / "Shared" / "PickaxeJuice.luau"),
            (MINING, MAP / "Server" / "PhysicalMining.luau"),
            (MINSERVICE, MAP / "Server" / "MiningService.luau"),
            (RUSH, MAP / "Server" / "SeamRush.luau"),
        ]
        for beta, copy in pairs:
            self.assertTrue(copy.is_file(), str(copy))
            self.assertEqual(beta.read_bytes(), copy.read_bytes(), str(copy))


class HeadlessProgressionTest(unittest.TestCase):
    def test_better_pick_breaks_three_hit_and_long_seams_faster(self) -> None:
        out = _run_mining(r'''
local order = { "wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium" }
local three = {}
local long = {}
for _, key in ipairs(order) do
    three[key] = clicksToBreak(key, 3)
    long[key] = clicksToBreak(key, 12)
end
want(three.wood == 3, "wood takes 3 clicks on a 3-hit seam, got " .. tostring(three.wood))
want(three.stone == 2, "stone takes 2 clicks on a 3-hit seam, got " .. tostring(three.stone))
want(three.copper == 1, "copper takes 1 click on a 3-hit seam, got " .. tostring(three.copper))
want(long.wood == 12, "wood takes 12 clicks on a 12-hit seam, got " .. tostring(long.wood))
want(long.stone < long.wood, "stone must beat wood on a long seam")
want(long.copper < long.stone, "copper must beat stone on a long seam")
want(long.gold < long.copper, "gold must beat copper on a long seam")
want(long.uranium <= long.gold, "uranium must not be slower than gold on a long seam")
for i = 2, #order do
    want(long[order[i]] <= long[order[i - 1]], order[i] .. " must not be slower than " .. order[i - 1])
    want(three[order[i]] <= three[order[i - 1]], order[i] .. " must not be slower on 3 hits")
end
print("PROGRESSION_CLICKS three=" .. three.wood .. "," .. three.stone .. "," .. three.copper
    .. " long=" .. long.wood .. "," .. long.stone .. "," .. long.copper .. "," .. long.gold .. "," .. long.uranium)
''')
        self.assertIn("PROGRESSION_CLICKS three=3,2,1 long=12,7,5,3,3", out)

    def test_tier_and_grade_floors_refuse_lower_picks(self) -> None:
        out = _run_mining(r'''
local function refuseOn(label, seamAttrs, tierKey, expected)
    local seam = makeSeam("Seam_gate_" .. label, 3, 1)
    for k, v in pairs(seamAttrs) do seam:SetAttribute(k, v) end
    HG.FOLDERS = { makeFolder(seam) }
    local p = makePlayer("Gate_" .. label, 1, true)
    setTier(p, tierKey)
    HG.CLOCK = 600
    want(Mining.strike(p, aim) == false, label .. " must refuse")
    want(p:GetAttribute("HG_LastRefusal") == expected, label .. " text: " .. tostring(p:GetAttribute("HG_LastRefusal")))
    want(seam:GetAttribute("MineStr") == nil, label .. " refused seam untouched")
    want((HG.IMPACT or 0) == 0, label .. " sends no juice")
end
refuseOn("DarkWood", { SeamTier = "dark", Grade = 2 }, "wood", "This seam needs a Stone Pickaxe.")
refuseOn("VaultStone", { SeamTier = "vault", Grade = 3 }, "stone", "This seam needs a Copper Pickaxe.")
refuseOn("Grade5Timber", { SeamTier = "timber", Grade = 5 }, "iron", "This seam needs a Gold Pickaxe.")
local dark2 = makeSeam("Seam_dark_ok", 3, 1)
dark2:SetAttribute("SeamTier", "dark")
dark2:SetAttribute("Grade", 2)
HG.FOLDERS = { makeFolder(dark2) }
local ps = makePlayer("StoneOK", 1, true)
setTier(ps, "stone")
HG.CLOCK = 700
want(Mining.strike(ps, aim) == true, "Stone pick lands on a Dark tier 2 seam")
local vault3 = makeSeam("Seam_vault_ok", 3, 1)
vault3:SetAttribute("SeamTier", "vault")
vault3:SetAttribute("Grade", 3)
HG.FOLDERS = { makeFolder(vault3) }
local pc = makePlayer("CopperOK", 1, true)
setTier(pc, "copper")
HG.CLOCK = 710
want(Mining.strike(pc, aim) == true, "Copper pick lands on a Vault grade III seam")
local gold5 = makeSeam("Seam_gold_ok", 3, 1)
gold5:SetAttribute("SeamTier", "vault")
gold5:SetAttribute("Grade", 5)
HG.FOLDERS = { makeFolder(gold5) }
local pg = makePlayer("GoldOK", 1, true)
setTier(pg, "gold")
HG.CLOCK = 720
want(Mining.strike(pg, aim) == true, "Gold pick lands on a Vault grade V seam")
print("GATES_OK")
''')
        self.assertIn("GATES_OK", out)

    def test_bare_hand_does_nothing(self) -> None:
        out = _run_mining(r'''
local seam = makeSeam("Seam_bare_prog", 3, 1)
HG.FOLDERS = { makeFolder(seam) }
local p = makePlayer("BareProg", 5, false)
HG.CLOCK = 900
want(Mining.strike(p, aim) == false, "bare hand refused")
want(p:GetAttribute("HG_LastRefusal") == "a bare hand cannot cut a seam; hold a pickaxe", "bare refusal text")
want(seam:GetAttribute("MineStr") == nil, "bare hand leaves MineStr nil")
want(seam:GetAttribute("LastHitPoints") == nil, "bare hand leaves LastHitPoints nil")
want(seam:GetAttribute("Spent") == false, "bare hand does not spend the seam")
print("BARE_PROGRESSION_OK")
''')
        self.assertIn("BARE_PROGRESSION_OK", out)


if __name__ == "__main__":
    unittest.main()
