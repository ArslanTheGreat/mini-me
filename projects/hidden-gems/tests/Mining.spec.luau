--!strict
-- Headless spec: `luau tests/Mining.spec.luau` from the project root.
-- No Roblox globals, so it runs in CI and on a build server without Studio.

local Mining = require("../src/shared/Mining")

local failures = 0

local function check(name: string, condition: boolean, detail: string?)
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

check("weights sum to 100", Mining.total_weight() == 100, tostring(Mining.total_weight()))
check("roll 0.00 is Common", Mining.roll_rarity(0.0) == "Common", Mining.roll_rarity(0.0))
check("roll 0.59 is Common", Mining.roll_rarity(0.59) == "Common", Mining.roll_rarity(0.59))
check("roll 0.60 is Rare", Mining.roll_rarity(0.60) == "Rare", Mining.roll_rarity(0.60))
check("roll 0.87 is Epic", Mining.roll_rarity(0.87) == "Epic", Mining.roll_rarity(0.87))
check("roll 0.97 is Legendary", Mining.roll_rarity(0.97) == "Legendary", Mining.roll_rarity(0.97))
check("roll 0.999 is Legendary", Mining.roll_rarity(0.999) == "Legendary", Mining.roll_rarity(0.999))
check("power scales with level", Mining.mining_power(2, 3) == 6, tostring(Mining.mining_power(2, 3)))
check("power scales with multiplier", Mining.mining_power(2, 3, 1.5) == 9, tostring(Mining.mining_power(2, 3, 1.5)))

local rejected = false
local ok, err = pcall(function()
	Mining.roll_rarity(1.0)
end)
if not ok and err ~= nil then
	rejected = true
end
check("roll 1.0 is rejected", rejected)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("mining spec: %d failed", failures))
end
