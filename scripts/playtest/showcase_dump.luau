--!nolint
-- Prints the real showcase palette as JSON lines so the offline design preview uses the
-- same numbers as the game. Run from the repository root:
--   ./.tools/luau scripts/playtest/showcase_dump.luau

local Showcase = require("../../projects/hidden-gems/src/shared/Showcase")
local Mining = require("../../projects/hidden-gems/src/shared/Mining")

local RARITY = {
	common = "Common",
	rare = "Rare",
	epic = "Epic",
	legendary = "Legendary",
	transcendent = "Legendary",
}

local function triple(values)
	return string.format("[%g,%g,%g]", values[1], values[2], values[3])
end

for _, tier in Showcase.tiers() do
	local rarity = RARITY[tier.id] or "Common"
	-- Surface weights: the full sequence only runs at one-in-eight or rarer, so the
	-- preview uses the table where the Legendary beats actually happen.
	local weights = Mining.weights(nil)
	local callouts = {}
	for _, text in tier.callouts do
		table.insert(callouts, string.format('"%s"', text))
	end
	print(string.format(
		'{"kind":"tier","id":"%s","label":"%s","color":%s,"sequence":%s,"odds":%.4f,"odds15":%.4f,"callouts":[%s]}',
		tier.id,
		tier.label,
		triple(tier.color),
		if tier.sequence then "true" else "false",
		Showcase.one_in(rarity, weights, 1),
		Showcase.one_in(rarity, weights, 1.5),
		table.concat(callouts, ",")
	))
end

for _, id in Showcase.zone_ids() do
	local zone = Showcase.zone(id)
	print(string.format('{"kind":"zone","id":"%s","accent":%s}', id, triple(zone.accent)))
end
