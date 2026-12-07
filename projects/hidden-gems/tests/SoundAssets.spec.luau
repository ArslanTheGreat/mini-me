--!strict
-- Headless spec: `luau tests/SoundAssets.spec.luau` from the project root.
-- No Roblox globals are needed; this pins the cue table itself.

local SoundAssets = require("../src/shared/SoundAssets")

local failures = 0

local function check(name: string, condition: boolean, detail: string?)
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local expected = {
	"Discovery",
	"PadPurchase",
	"PickaxeImpact",
	"PickaxeSwing",
	"VeinBreak",
}
local names = SoundAssets.names()
check("five cues are registered", #names == 5, tostring(#names))
check("cue names are sorted", table.concat(names, ",") == table.concat(expected, ","), table.concat(names, ","))

for _, name in names do
	local cue = SoundAssets.cue(name)
	check(name .. " uses a client sound", string.find(cue.id, "rbxasset://sounds/", 1, true) == 1, cue.id)
	check(name .. " has positive volume", cue.volume > 0, tostring(cue.volume))
	check(name .. " has positive speed", cue.speed > 0, tostring(cue.speed))
	check(name .. " has a valid rolloff distance", cue.maxDistance == nil or cue.maxDistance > 0, tostring(cue.maxDistance))
end

local rejected = false
local ok = pcall(function()
	SoundAssets.cue("not-a-cue")
end)
if not ok then
	rejected = true
end
check("unknown cue is rejected", rejected)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("sound assets spec: %d failed", failures))
end
