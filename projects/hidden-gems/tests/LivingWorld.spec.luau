--!strict
-- v55 headless spec: the Living World's pure data and the mining rhythm maths.

local Discoveries = require("../src/shared/Discoveries")
local Mining = require("../src/shared/Mining")
local Mythicals = require("../src/shared/Mythicals")
local Wayfarers = require("../src/shared/Wayfarers")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

check("catalogue validates", #Discoveries.validate() == 0, table.concat(Discoveries.validate(), "; "))
check("twenty-eight authored discoveries", Discoveries.count() == 28, tostring(Discoveries.count()))
check("twenty-two built waystones", #Discoveries.markers() == 22, tostring(#Discoveries.markers()))
check("eighteen repeatable echo sites", #Discoveries.echo_sites() == 18, tostring(#Discoveries.echo_sites()))

local kinds: { [string]: number } = {}
local biomes: { [string]: boolean } = {}
for _, entry in Discoveries.list() do
	kinds[entry.kind] = (kinds[entry.kind] or 0) + 1
	biomes[entry.biome] = true
	check("unique discovery " .. entry.id, Discoveries.by_id(entry.id) == entry)
	check("positive reward " .. entry.id, entry.reward > 0)
	check("guide text " .. entry.id, entry.hint ~= "" and entry.lore ~= "")
end
check("three wayfarer meetings", (kinds.npc or 0) == 3, tostring(kinds.npc or 0))
check("three mythical sightings", (kinds.mythical or 0) == 3, tostring(kinds.mythical or 0))
check("ten landmarks", (kinds.landmark or 0) == 10, tostring(kinds.landmark or 0))
check("every launch biome is represented", biomes["Gateway Meadow"] == true and biomes["Whispering Pines"] == true and biomes["Sunken Lake"] == true and biomes["Redstone Canyon"] == true and biomes["Frost Ridge"] == true and biomes["Ashen Reach"] == true and biomes["Mossback Highlands"] == true and biomes["Glasswater Deeps"] == true and biomes["Skyreach"] == true)
check("the Cinder Descent has field notes", biomes["Cinder Descent"] == true)
check("unknown discovery is rejected", not pcall(function()
	Discoveries.require("not-a-field-note")
end))

local fake: { [string]: boolean } = {}
for _, entry in Discoveries.list() do
	if entry.kind == "landmark" then
		fake[entry.id] = true
	end
end
local landmarkDone, landmarkTotal = Discoveries.progress(fake, "landmark", nil)
check("landmark progress counts ten", landmarkDone == 10 and landmarkTotal == 10, string.format("%d/%d", landmarkDone, landmarkTotal))
local reefDone, reefTotal = Discoveries.progress({}, nil, "Glasswater Deeps", true)
check("marker-only reef quest is two stones", reefDone == 0 and reefTotal == 2, string.format("%d/%d", reefDone, reefTotal))
local namedDone, namedTotal = Discoveries.progress(fake, "landmark", nil, true, { "wayfarers_gate", "whispering_shrine" })
check("target ids narrow a quest to its named places", namedDone == 2 and namedTotal == 2, string.format("%d/%d", namedDone, namedTotal))

check("mythical catalogue validates", #Mythicals.validate() == 0, table.concat(Mythicals.validate(), "; "))
check("three mythicals", #Mythicals.list() == 3, tostring(#Mythicals.list()))
for _, mythical in Mythicals.list() do
	local first = Mythicals.orbit(mythical, 0)
	local again = Mythicals.orbit(mythical, 0)
	local later = Mythicals.orbit(mythical, 4)
	check("orbit is deterministic " .. mythical.id, first.x == again.x and first.y == again.y and first.z == again.z)
	check("orbit moves " .. mythical.id, first.x ~= later.x or first.z ~= later.z)
	local dx = first.x - mythical.center.x
	local dz = first.z - mythical.center.z
	check("orbit stays on its ring " .. mythical.id, math.abs(math.sqrt(dx * dx + dz * dz) - mythical.radius) < 0.001)
	check("sighting matches a field note " .. mythical.id, Discoveries.by_id(mythical.discoveryId) ~= nil)
end

check("wayfarer catalogue validates", #Wayfarers.validate() == 0, table.concat(Wayfarers.validate(), "; "))
check("three wayfarers", #Wayfarers.list() == 3, tostring(#Wayfarers.list()))
check("unknown wayfarer is rejected", not pcall(function()
	Wayfarers.require("not-a-wayfarer")
end))

local orin = Wayfarers.require("orin")
local nia = Wayfarers.require("nia")
local vael = Wayfarers.require("vael")
check("orin starts at his intro", Wayfarers.node_for(orin, nil, {}) == "intro")
check("orin offers the hand-in node when ready", Wayfarers.node_for(orin, "active", fake) == "ready")
check("orin shows the completed node", Wayfarers.node_for(orin, "done", {}) == "done")
local orinDone, orinTotal = Wayfarers.progress(orin, fake)
check("orin's quest counts five named landmarks", orinDone == 5 and orinTotal == 5, string.format("%d/%d", orinDone, orinTotal))
local orinTargets = orin.quest.targetIds or {}
check("orin names exactly five targets", #orinTargets == 5, tostring(#orinTargets))
local niaDone, niaTotal = Wayfarers.progress(nia, { npc_nia = true })
check("nia does not count her own meeting", niaDone == 0 and niaTotal == 2, string.format("%d/%d", niaDone, niaTotal))
local vaelDone, vaelTotal = Wayfarers.progress(vael, { myth_aurora = true })
check("vael clamps a mythical sighting to one", vaelDone == 1 and vaelTotal == 1, string.format("%d/%d", vaelDone, vaelTotal))

local choiceCount = 0
for _, node in orin.nodes do
	for _, choice in node.choices do
		choiceCount += 1
		check("orin choice has a label", choice.label ~= "")
		if choice.next then
			check("orin choice points at a real node", orin.nodes[choice.next] ~= nil, choice.next)
		end
	end
end
check("orin has a real dialogue tree", choiceCount >= 8, tostring(choiceCount))

check("a fresh chain starts at one", Mining.chain_step(0, 10) == 1)
check("a quick swing extends the chain", Mining.chain_step(1, 0.42) == 2)
check("a longer pause starts over", Mining.chain_step(8, 2.0) == 1)
check("the chain caps at nine", Mining.chain_step(9, 0.3) == 9)
check("negative time resets", Mining.chain_step(4, -0.1) == 1)
check("the chain bonus stays bounded", Mining.chain_bonus(9) > 1.1 and Mining.chain_bonus(9) < 1.13, tostring(Mining.chain_bonus(9)))
check("one swing has no rhythm bonus", Mining.chain_bonus(1) == 1)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("living world spec: %d failed", failures))
end
