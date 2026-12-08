--!strict
-- Headless spec for the twelve living-gem cards and the three-slot party deck.

local Cards = require("../src/shared/Cards")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local catalog = Cards.catalog()
check("catalog contains twelve cards", #catalog == 12, tostring(#catalog))
local ids: { [string]: boolean } = {}
local seenElements: { [string]: boolean } = {}
for _, card in catalog do
	check("card " .. card.id .. " is unique", not ids[card.id], card.id)
	ids[card.id] = true
	check("card " .. card.id .. " has a name", card.name ~= "", card.name)
	check("card " .. card.id .. " has a passive", card.passive.id ~= "", card.passive.id)
	check("card " .. card.id .. " has valid base stats", card.attributes.miningPower >= 1 and card.attributes.luckBonus >= 1)
	seenElements[card.element] = true
end
check("all five elements appear", seenElements.Verdant and seenElements.Prismatic and seenElements.Volcanic and seenElements.Cryo and seenElements.Abyssal)
check("unknown card lookup returns nil", Cards.by_id("not-a-card") == nil)

local mica = Cards.require("mica")
local stats1 = Cards.stats(mica, 1, 0)
local stats5 = Cards.stats(mica, 5, 0)
local fused = Cards.stats(mica, 5, 3)
check("level raises mining power", stats5.miningPower > stats1.miningPower)
check("fusion raises mining power", fused.miningPower > stats5.miningPower)
check("stats are bounded at max level", Cards.stats(mica, 999, 0).miningPower == Cards.stats(mica, 100, 0).miningPower)
check("cards reach level one hundred", Cards.max_level() == 100, tostring(Cards.max_level()))
check("owned cards carry an instance handle", Cards.default_owned("mica").instanceId == "mica:01")
check("fusion five displays as Transcendent", Cards.display_rarity("Epic", 5) == "Transcendent")
check("fusion below five keeps its rarity", Cards.display_rarity("Epic", 4) == "Epic")
local micaActive = Cards.active_profile(mica.active)
if micaActive then
	check("active profiles are shared data", micaActive.duration > 0, tostring(micaActive.duration))
else
	check("active profiles are shared data", false, "missing profile")
end

local owned = Cards.owned_from_discovered({
	mica = true,
	sable = true,
	cinder = true,
	halcyon = true,
	bogus = true,
})
check("owned cards follow discoveries", owned.mica ~= nil and owned.halcyon ~= nil)
check("bogus card is not owned", owned.bogus == nil)
check("unknown card cannot be equipped", Cards.validate_deck({ "bogus" }, owned) == false)
check("deck rejects duplicates", Cards.validate_deck({ "mica", "mica" }, owned) == false)
check("deck rejects more than three", Cards.validate_deck({ "mica", "sable", "cinder", "halcyon" }, owned) == false)
check("valid deck passes", Cards.validate_deck({ "mica", "sable", "cinder" }, owned) == true)

local bonus = Cards.deck_bonus({ "mica", "sable", "cinder" }, owned)
check("leader is slot one", bonus.leader == "mica", tostring(bonus.leader))
check("support contributions are half", bonus.contribution.mica == 1 and bonus.contribution.sable == 0.5)
check("deck gives a mining bonus", bonus.attributes.miningPower > 1)
check("deck exposes passives", #bonus.passives == 3, tostring(#bonus.passives))
check("leader exposes its active", bonus.active ~= nil and not bonus.active.isPassive)
-- Mica leads (+6%), while Sable's +8% luck is a support passive and contributes half.
check("support passives use the fifty-percent contribution", math.abs(bonus.attributes.luckBonus - 1.095) < 0.0001, tostring(bonus.attributes.luckBonus))
check("leader passive applies in full", math.abs(bonus.attributes.miningPower - 1.265) < 0.0001, tostring(bonus.attributes.miningPower))
local empty = Cards.deck_bonus({}, owned)
check("empty deck is neutral", empty.attributes.miningPower == 1 and empty.leader == nil)

local auto = Cards.auto_deck({ mica = true, sable = true, cinder = true, halcyon = true })
check("auto deck is capped", #auto == 3, tostring(#auto))
check("auto deck leads with legendary", auto[1] == "halcyon", auto[1])
local onlyOne = Cards.auto_deck({ sable = true })
check("auto deck handles one card", #onlyOne == 1 and onlyOne[1] == "sable")

check("upgrade has a cost", Cards.upgrade_cost(1) == 30 and Cards.upgrade_cost(5) > Cards.upgrade_cost(1))
check("upgrade is blocked without gems", Cards.can_upgrade(Cards.default_owned("mica"), 0) == false)
check("upgrade is allowed with gems", Cards.can_upgrade(Cards.default_owned("mica"), 30) == true)
check("max level blocks upgrade", Cards.can_upgrade({ instanceId = "mica:01", id = "mica", level = 100, fusion = 0 }, 99999999) == false)
check("level ninety-nine still upgrades", Cards.can_upgrade({ instanceId = "mica:01", id = "mica", level = 99, fusion = 0 }, 99999999) == true)
check("fusion requires level five", Cards.can_fuse({ instanceId = "mica:01", id = "mica", level = 4, fusion = 0 }, 99999) == false)
check("fusion is allowed at level five", Cards.can_fuse({ instanceId = "mica:01", id = "mica", level = 5, fusion = 0 }, Cards.fuse_cost(5, 0)) == true)
check("fusion cost rises with rank", Cards.fuse_cost(5, 1) > Cards.fuse_cost(5, 0))
check("fusion label marks five ranks", Cards.fusion_label(3) == "★★★☆☆", Cards.fusion_label(3))

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("cards spec: %d failed", failures))
end
