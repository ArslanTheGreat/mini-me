--!strict
-- Headless spec for the Gem Muse summon plan: one body per Muse, a distinct style
-- signature, bounded offsets, and rank accents that only add parts above the body.

local _Mining = require("../src/shared/Mining")
local Muses = require("../src/shared/Muses")
local MuseGirl = require("../src/shared/MuseGirl")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local seen_styles: { [string]: boolean } = {}
local plans: { [string]: MuseGirl.Plan } = {}

for _, muse in Muses.list() do
	local plan = MuseGirl.plan(muse.id, 1)
	if not plan then
		check("plan exists for " .. muse.id, false)
		continue
	end
	plans[muse.id] = plan
	check("plan " .. muse.id .. " keeps the gem name", plan.name == muse.name, plan.name)
	check("plan " .. muse.id .. " has the authored height", math.abs(plan.height - 4.53) < 0.001, tostring(plan.height))

	local style = MuseGirl.style(muse.id)
	check("style " .. muse.id .. " is named", style ~= "none", style)
	check("style " .. muse.id .. " is unique", not seen_styles[style], style)
	seen_styles[style] = true

	local has_root = false
	local has_chest = false
	local has_face = false
	local orbit = 0
	local lowest = math.huge
	local highest = -math.huge
	for _, part in plan.parts do
		check("part " .. muse.id .. "/" .. part.name .. " has size", part.size[1] > 0 and part.size[2] > 0 and part.size[3] > 0)
		check("part " .. muse.id .. "/" .. part.name .. " stays inside the width", math.abs(part.offset[1]) <= 1.05, tostring(part.offset[1]))
		check("part " .. muse.id .. "/" .. part.name .. " stays inside the depth", math.abs(part.offset[3]) <= 0.80, tostring(part.offset[3]))
		for channel = 1, 3 do
			check("part " .. muse.id .. "/" .. part.name .. " colour channel", part.color[channel] >= 0 and part.color[channel] <= 255)
		end
		if part.name == "Root" then
			has_root = true
		else
			lowest = math.min(lowest, part.offset[2] - part.size[2] / 2)
			highest = math.max(highest, part.offset[2] + part.size[2] / 2)
		end
		if part.name == "ChestGem" then has_chest = true end
		if part.name == "Face" then has_face = true end
		if part.orbit then orbit += 1 end
	end
	check("plan " .. muse.id .. " has a root", has_root)
	check("plan " .. muse.id .. " has a chest gem", has_chest)
	check("plan " .. muse.id .. " has a face", has_face)
	check("plan " .. muse.id .. " has five orbit shards", orbit == 5, tostring(orbit))
	check("plan " .. muse.id .. " has the sole at 0.35", math.abs(lowest - 0.35) < 0.01, tostring(lowest))
	check("plan " .. muse.id .. " has the body under the spec", highest <= 5.60, tostring(highest))
end

check("all twelve Muses have a plan", #Muses.list() == 12 and next(plans) ~= nil)

local rank1 = MuseGirl.plan("mica", 1)
local rank3 = MuseGirl.plan("mica", 3)
local rank5 = MuseGirl.plan("mica", 5)
check("rank plans exist", rank1 ~= nil and rank3 ~= nil and rank5 ~= nil)
if rank1 and rank3 and rank5 then
	check("rank three adds six halo parts", #rank3.parts == #rank1.parts + 6, tostring(#rank3.parts - #rank1.parts))
	check("rank five adds the crown", #rank5.parts == #rank3.parts + 4, tostring(#rank5.parts - #rank3.parts))
	check("rank three keeps the body", rank3.height == rank1.height)
end

check("unknown Muse has no plan", MuseGirl.plan("bogus", 1) == nil)
check("style is stable", MuseGirl.style("mica") == "headlamp", MuseGirl.style("mica"))
check("unknown style is none", MuseGirl.style("bogus") == "none", MuseGirl.style("bogus"))

if failures > 0 then
	error(string.format("%d MuseGirl checks failed", failures))
end
print("MuseGirl spec passed")
