--!strict
-- The v55 Field Guide: hand-authored things worth noticing across the whole frontier.
--
-- A discovery is not a quest marker and not a gem. It is a place, a person or a creature
-- the world rewards a player for slowing down for. The catalogue is pure data so the
-- server can decide proximity and the headless tests can prove the map coverage without
-- a Roblox viewport.
--
-- Echo sites are separate on purpose. The 28 field notes are finite authored lore; the
-- echo wisps respawn on a per-player timer forever, which is what keeps a finished guide
-- from becoming a finished world.

export type Kind = "landmark" | "lore" | "secret" | "npc" | "mythical"

export type Vec = {
	x: number,
	y: number,
	z: number,
}

export type Entry = {
	id: string,
	name: string,
	kind: Kind,
	biome: string,
	-- A short instruction for the locked card. It never says the exact coordinates:
	-- the guide should invite a walk, not turn exploration into waypoint grocery shopping.
	hint: string,
	lore: string,
	reward: number,
	radius: number,
	position: Vec,
	color: { number },
	-- NPC meetings and mythical sightings are tracked by the server's own interaction,
	-- not by standing next to a marker. Only markers get a built waystone.
	marker: boolean,
}

export type EchoSite = {
	id: string,
	biome: string,
	position: Vec,
}

local ENTRIES: { Entry } = {
	-- Gateway Meadow ---------------------------------------------------------
	{
		id = "wayfarers_gate",
		name = "The Wayfarer's Gate",
		kind = "landmark",
		biome = "Gateway Meadow",
		hint = "Start where every road out of the quarry begins.",
		lore = "The arch was cut from one seam of amberstone. Caravans still tap it twice for luck before choosing a road.",
		reward = 12,
		radius = 18,
		position = { x = 0, y = 1.2, z = 44 },
		color = { 255, 214, 110 },
		marker = true,
	},
	{
		id = "sunrise_camp",
		name = "Sunrise Camp",
		kind = "lore",
		biome = "Gateway Meadow",
		hint = "Find the warm ring of stones beside the south meadow trail.",
		lore = "A camp for crews who leave before dawn. Someone scratched twelve little gem shapes into the kettle lid.",
		reward = 14,
		radius = 17,
		position = { x = -14, y = 1.2, z = 96 },
		color = { 255, 174, 92 },
		marker = true,
	},
	-- Whispering Pines ------------------------------------------------------
	{
		id = "whispering_shrine",
		name = "The Whispering Shrine",
		kind = "landmark",
		biome = "Whispering Pines",
		hint = "Follow the pine branch west until the stone lintel appears.",
		lore = "The shrine has no idol. Miners leave a single uncut stone instead, so the mountain has something to answer.",
		reward = 18,
		radius = 19,
		position = { x = -140, y = 1.2, z = 176 },
		color = { 155, 240, 178 },
		marker = true,
	},
	{
		id = "pine_heart",
		name = "Heart of the Pines",
		kind = "secret",
		biome = "Whispering Pines",
		hint = "Stand in the hush where the pine trail folds back on itself.",
		lore = "The oldest pine rings with a note too low to hear. Put a hand on the bark and the whole forest seems to lean in.",
		reward = 24,
		radius = 18,
		position = { x = -108, y = 1.2, z = 190 },
		color = { 108, 226, 176 },
		marker = true,
	},
	-- Sunken Lake -----------------------------------------------------------
	{
		id = "sunken_dock",
		name = "The Sunken Dock",
		kind = "landmark",
		biome = "Sunken Lake",
		hint = "Walk the lake trail until the boards run out over still water.",
		lore = "The dock is older than the quarry road. Its posts are cut from trees that no longer grow on this side of the ridge.",
		reward = 16,
		radius = 17,
		position = { x = 125, y = 1.95, z = 158 },
		color = { 120, 226, 244 },
		marker = true,
	},
	{
		id = "glimmer_isle",
		name = "Glimmer Isle",
		kind = "secret",
		biome = "Sunken Lake",
		hint = "Cross the shallows to the little island with the broad tree.",
		lore = "Every seventh night the water around the island holds a second sky. The fish gather beneath it and do not move.",
		reward = 26,
		radius = 17,
		position = { x = 150, y = 2.2, z = 170 },
		color = { 190, 245, 255 },
		marker = true,
	},
	-- Redstone Canyon -------------------------------------------------------
	{
		id = "redstone_arch",
		name = "The Redstone Arch",
		kind = "landmark",
		biome = "Redstone Canyon",
		hint = "Pass under the great arch on the canyon road.",
		lore = "Wind carved the arch, then miners smoothed its feet. The red bands above record nine dry seasons and one very wet one.",
		reward = 18,
		radius = 19,
		position = { x = 0, y = 1.2, z = 244 },
		color = { 255, 146, 98 },
		marker = true,
	},
	{
		id = "canyon_echo",
		name = "The Answering Wall",
		kind = "secret",
		biome = "Redstone Canyon",
		hint = "Find the canyon bend where a shout comes back wrong.",
		lore = "The wall repeats a voice a half-step lower, as if someone enormous is humming along from inside the rock.",
		reward = 25,
		radius = 19,
		position = { x = 0, y = 1.2, z = 300 },
		color = { 236, 112, 84 },
		marker = true,
	},
	-- Frost Ridge -----------------------------------------------------------
	{
		id = "frost_obelisk",
		name = "The Frost Obelisk",
		kind = "landmark",
		biome = "Frost Ridge",
		hint = "Climb the north trail to the blue pillar above the pond.",
		lore = "The obelisk is warm to the touch. Snow melts in a perfect ring around it and refreezes before it can run.",
		reward = 20,
		radius = 19,
		position = { x = -132, y = 1.2, z = 278 },
		color = { 190, 244, 255 },
		marker = true,
	},
	{
		id = "frozen_heart",
		name = "The Frozen Heart",
		kind = "secret",
		biome = "Frost Ridge",
		hint = "Cross the frozen pond and look beneath the clearest pane.",
		lore = "A flower is suspended under the ice, still blooming. The cold here is a promise, not an accident.",
		reward = 28,
		radius = 18,
		position = { x = -132, y = 1.2, z = 348 },
		color = { 124, 210, 255 },
		marker = true,
	},
	-- Ashen Reach -----------------------------------------------------------
	{
		id = "ashen_gate",
		name = "The Ashen Gate",
		kind = "landmark",
		biome = "Ashen Reach",
		hint = "Follow the north road until the grass gives way to black sand.",
		lore = "The gate marks the old edge of the burn. Its hinges are seized, but the arch still frames the mountain like a portrait.",
		reward = 22,
		radius = 19,
		position = { x = 0, y = 1.2, z = 500 },
		color = { 255, 128, 78 },
		marker = true,
	},
	{
		id = "ashen_spine",
		name = "The Cinder Spine",
		kind = "lore",
		biome = "Ashen Reach",
		hint = "Walk the black-sand trail between the glowing fissures.",
		lore = "The fissures breathe in time. Old crews called the ridge a sleeping animal and never built anything taller than a tent on it.",
		reward = 24,
		radius = 20,
		position = { x = 0, y = 1.2, z = 560 },
		color = { 255, 102, 72 },
		marker = true,
	},
	-- Mossback Highlands ----------------------------------------------------
	{
		id = "mossback_arch",
		name = "The Mossback Arch",
		kind = "landmark",
		biome = "Mossback Highlands",
		hint = "Take the western branch to the long stone colonnade.",
		lore = "The arch was a gate once. Now moss reads its old carvings like a patient scholar, one winter at a time.",
		reward = 24,
		radius = 19,
		position = { x = -340, y = 1.2, z = 570 },
		color = { 155, 240, 178 },
		marker = true,
	},
	{
		id = "mossback_ring",
		name = "The Quiet Ring",
		kind = "secret",
		biome = "Mossback Highlands",
		hint = "Walk the highland loop until the stones stand in a circle.",
		lore = "No one remembers who set the ring. The grass inside is always shorter, and tools left there are always found sharper.",
		reward = 30,
		radius = 21,
		position = { x = -295, y = 1.2, z = 630 },
		color = { 90, 214, 152 },
		marker = true,
	},
	-- Glasswater Deeps ------------------------------------------------------
	{
		id = "reef_dock",
		name = "The Glasswater Dock",
		kind = "landmark",
		biome = "Glasswater Deeps",
		hint = "Follow the east boardwalk to the water's edge.",
		lore = "The dock floats over a drowned valley. On still mornings you can see the old rooftops through the reef light.",
		reward = 26,
		radius = 18,
		position = { x = 250, y = 1.95, z = 604 },
		color = { 100, 238, 218 },
		marker = true,
	},
	{
		id = "reef_dome",
		name = "The Reef Dome",
		kind = "lore",
		biome = "Glasswater Deeps",
		hint = "Dive beneath the boardwalk and follow the teal glow.",
		lore = "The dome is not a ruin. It is a shell, grown by something patient that has not needed the surface for a very long time.",
		reward = 32,
		radius = 24,
		position = { x = 345, y = -23, z = 628 },
		color = { 84, 226, 255 },
		marker = true,
	},
	-- Skyreach --------------------------------------------------------------
	{
		id = "sky_dock",
		name = "The Skyreach Dock",
		kind = "landmark",
		biome = "Skyreach",
		hint = "Take the sky lift up, then step onto the open dock.",
		lore = "The dock hangs from a keel no one can see. Ropes creak against a wind that smells faintly of rain and warm stone.",
		reward = 30,
		radius = 20,
		position = { x = 24, y = 82, z = 620 },
		color = { 255, 226, 150 },
		marker = true,
	},
	{
		id = "sky_high",
		name = "The High Island",
		kind = "secret",
		biome = "Skyreach",
		hint = "Cross the bridges and climb to the highest grass.",
		lore = "The high island is the only place in the frontier where the stars are visible at noon. They are very faint. They are definitely there.",
		reward = 40,
		radius = 19,
		position = { x = -58, y = 88.2, z = 682 },
		color = { 255, 214, 110 },
		marker = true,
	},
	{
		id = "sky_bridge",
		name = "The Long Step",
		kind = "lore",
		biome = "Skyreach",
		hint = "Pause in the middle of the east sky bridge.",
		lore = "The bridge was built by a crew who refused to look down. Their boots left scuff marks in a perfectly straight line.",
		reward = 28,
		radius = 18,
		position = { x = 57, y = 83, z = 645 },
		color = { 246, 205, 108 },
		marker = true,
	},
	-- Cinder Descent --------------------------------------------------------
	{
		id = "ember_crane",
		name = "The Ember Crane",
		kind = "landmark",
		biome = "Cinder Descent",
		hint = "Descend to the Ember Shelf and find the crane above the bridge.",
		lore = "The crane still holds a basket half full of crystal. Whoever lowered the last load never came back for the rest.",
		reward = 34,
		radius = 24,
		position = { x = 1200, y = -39, z = -2 },
		color = { 255, 174, 92 },
		marker = true,
	},
	{
		id = "grotto_heart",
		name = "The Grotto Heart",
		kind = "secret",
		biome = "Cinder Descent",
		hint = "Find the bright green heart at the back of the Glasswater Grotto.",
		lore = "The heart beats once a minute. Every mushroom in the cavern brightens at exactly the same time.",
		reward = 44,
		radius = 24,
		position = { x = 1200, y = -299, z = 8 },
		color = { 100, 238, 218 },
		marker = true,
	},
	{
		id = "abyssal_geode",
		name = "The Abyssal Geode",
		kind = "secret",
		biome = "Cinder Descent",
		hint = "Reach the Molten Abyssal Core and stand before the geode.",
		lore = "The geode is older than the mountain's fire. Its centre is cold, and the cold has a sound like a held breath.",
		reward = 60,
		radius = 26,
		position = { x = 1200, y = -799, z = -4 },
		color = { 255, 112, 156 },
		marker = true,
	},
	-- Wayfarers -------------------------------------------------------------
	{
		id = "npc_orin",
		name = "Orin, the Cartographer",
		kind = "npc",
		biome = "Gateway Meadow",
		hint = "Talk to the cartographer at the Wayfarer's Cairn.",
		lore = "Orin has drawn every road twice: once as it is, once as it should be. He keeps both maps in the same battered case.",
		reward = 10,
		radius = 0,
		position = { x = 31, y = 1.2, z = 199 },
		color = { 255, 214, 110 },
		marker = false,
	},
	{
		id = "npc_nia",
		name = "Nia, the Tidekeeper",
		kind = "npc",
		biome = "Glasswater Deeps",
		hint = "Talk to the tidekeeper on the Glasswater boardwalk.",
		lore = "Nia counts the reef's breaths instead of its fish. She says the water tells you when something large is thinking.",
		reward = 10,
		radius = 0,
		position = { x = 240, y = 1.95, z = 604 },
		color = { 100, 238, 218 },
		marker = false,
	},
	{
		id = "npc_vael",
		name = "Vael, the Skykeeper",
		kind = "npc",
		biome = "Skyreach",
		hint = "Talk to the skykeeper on the Skyreach dock.",
		lore = "Vael keeps a ledger of things that fly past the island. Most entries are birds. Three are not.",
		reward = 10,
		radius = 0,
		position = { x = 20, y = 82, z = 612 },
		color = { 246, 205, 108 },
		marker = false,
	},
	-- Mythicals -------------------------------------------------------------
	{
		id = "myth_aurora",
		name = "Aurora, the Frost Stag",
		kind = "mythical",
		biome = "Frost Ridge",
		hint = "Look for blue antlers moving through the snow.",
		lore = "Aurora's antlers hold the last light of a sun that set before the ridge had a name. She lets the snow decide where she walks.",
		reward = 46,
		radius = 44,
		position = { x = -132, y = 1, z = 330 },
		color = { 140, 236, 255 },
		marker = false,
	},
	{
		id = "myth_tidecrown",
		name = "The Tidecrown",
		kind = "mythical",
		biome = "Glasswater Deeps",
		hint = "Dive deep and watch the reef light for a long shadow.",
		lore = "The Tidecrown is older than the reef. It wears a crown of drowned stars and leaves a trail of tiny moons in the water.",
		reward = 54,
		radius = 44,
		position = { x = 345, y = -18, z = 610 },
		color = { 96, 220, 255 },
		marker = false,
	},
	{
		id = "myth_aetherwing",
		name = "The Aetherwing",
		kind = "mythical",
		biome = "Skyreach",
		hint = "Stand on a sky island and look above the clouds.",
		lore = "The Aetherwing carries a whole meadow on its back. The grass has never been cut, and the flowers face the wrong way.",
		reward = 64,
		radius = 56,
		position = { x = 0, y = 100, z = 620 },
		color = { 255, 226, 150 },
		marker = false,
	},
}

local ECHO_SITES: { EchoSite } = {
	{ id = "echo_meadow_east", biome = "Gateway Meadow", position = { x = 42, y = 1.4, z = 108 } },
	{ id = "echo_meadow_west", biome = "Gateway Meadow", position = { x = -34, y = 1.4, z = 104 } },
	{ id = "echo_pines_north", biome = "Whispering Pines", position = { x = -154, y = 1.4, z = 158 } },
	{ id = "echo_pines_south", biome = "Whispering Pines", position = { x = -66, y = 1.4, z = 160 } },
	{ id = "echo_lake_east", biome = "Sunken Lake", position = { x = 148, y = 1.4, z = 140 } },
	{ id = "echo_canyon_west", biome = "Redstone Canyon", position = { x = -68, y = 1.4, z = 252 } },
	{ id = "echo_canyon_east", biome = "Redstone Canyon", position = { x = 68, y = 1.4, z = 282 } },
	{ id = "echo_frost_trail", biome = "Frost Ridge", position = { x = -160, y = 1.4, z = 300 } },
	{ id = "echo_ashen_south", biome = "Ashen Reach", position = { x = -78, y = 1.4, z = 440 } },
	{ id = "echo_ashen_north", biome = "Ashen Reach", position = { x = 80, y = 1.4, z = 524 } },
	{ id = "echo_mossback_gate", biome = "Mossback Highlands", position = { x = -220, y = 1.4, z = 560 } },
	{ id = "echo_mossback_loop", biome = "Mossback Highlands", position = { x = -330, y = 1.4, z = 620 } },
	{ id = "echo_reef_dock", biome = "Glasswater Deeps", position = { x = 282, y = 1.4, z = 596 } },
	{ id = "echo_reef_deep", biome = "Glasswater Deeps", position = { x = 330, y = -6, z = 628 } },
	{ id = "echo_sky_dock", biome = "Skyreach", position = { x = -80, y = 82, z = 620 } },
	{ id = "echo_sky_east", biome = "Skyreach", position = { x = 60, y = 84, z = 650 } },
	{ id = "echo_ember", biome = "Cinder Descent", position = { x = 1200, y = -38, z = 22 } },
	{ id = "echo_grotto", biome = "Cinder Descent", position = { x = 1200, y = -298, z = 22 } },
}

local BY_ID: { [string]: Entry } = {}
for _, entry in ENTRIES do
	BY_ID[entry.id] = entry
end

local Discoveries = {}

function Discoveries.list(): { Entry }
	return ENTRIES
end

function Discoveries.markers(): { Entry }
	local markers: { Entry } = {}
	for _, entry in ENTRIES do
		if entry.marker then
			table.insert(markers, entry)
		end
	end
	return markers
end

function Discoveries.by_id(id: string): Entry?
	return BY_ID[id]
end

function Discoveries.require(id: string): Entry
	return assert(BY_ID[id], string.format("unknown discovery %q", id))
end

function Discoveries.echo_sites(): { EchoSite }
	return ECHO_SITES
end

function Discoveries.count(): number
	return #ENTRIES
end

-- Count the found ids matching one quest target. Keeping this pure means the server and
-- the guide always agree on whether a quest is ready to hand in.
function Discoveries.progress(
	found: { [string]: boolean },
	targetKind: Kind?,
	targetBiome: string?,
	markersOnly: boolean?,
	targetIds: { string }?
): (number, number)
	local wanted: { [string]: boolean }? = nil
	if targetIds then
		wanted = {}
		for _, id in targetIds do
			wanted[id] = true
		end
	end
	local done, total = 0, 0
	for _, entry in ENTRIES do
		if (targetKind == nil or entry.kind == targetKind)
			and (targetBiome == nil or entry.biome == targetBiome)
			and (not markersOnly or entry.marker)
			and (wanted == nil or wanted[entry.id] == true) then
			total += 1
			if found[entry.id] then
				done += 1
			end
		end
	end
	return done, total
end

function Discoveries.found_ids(found: { [string]: boolean }): { string }
	local ids: { string } = {}
	for _, entry in ENTRIES do
		if found[entry.id] then
			table.insert(ids, entry.id)
		end
	end
	return ids
end

local function finite(value: number): boolean
	return value == value and value ~= math.huge and value ~= -math.huge
end

local function colour_ok(colour: { number }): boolean
	if #colour ~= 3 then
		return false
	end
	for _, channel in colour do
		if not finite(channel) or channel < 0 or channel > 255 then
			return false
		end
	end
	return true
end

function Discoveries.validate(): { string }
	local problems: { string } = {}
	local seen: { [string]: boolean } = {}
	local markerCount = 0
	for _, entry in ENTRIES do
		if seen[entry.id] then
			table.insert(problems, "duplicate discovery id " .. entry.id)
		end
		seen[entry.id] = true
		if entry.id == "" or entry.name == "" or entry.biome == "" then
			table.insert(problems, "a discovery has an empty identity field")
		end
		if entry.kind ~= "landmark" and entry.kind ~= "lore" and entry.kind ~= "secret"
			and entry.kind ~= "npc" and entry.kind ~= "mythical" then
			table.insert(problems, entry.id .. " has an unknown kind")
		end
		if entry.hint == "" or entry.lore == "" then
			table.insert(problems, entry.id .. " is missing its guide text")
		end
		if entry.reward < 1 or entry.reward ~= math.floor(entry.reward) then
			table.insert(problems, entry.id .. " needs a positive whole reward")
		end
		if not finite(entry.radius) or entry.radius < 0 then
			table.insert(problems, entry.id .. " needs a non-negative radius")
		end
		if entry.marker and entry.radius < 8 then
			table.insert(problems, entry.id .. " is a marker with a radius under eight studs")
		end
		if not colour_ok(entry.color) then
			table.insert(problems, entry.id .. " needs an RGB triple")
		end
		if not finite(entry.position.x) or not finite(entry.position.y) or not finite(entry.position.z) then
			table.insert(problems, entry.id .. " needs a finite position")
		end
		if entry.marker then
			markerCount += 1
		end
	end
	if markerCount < 15 then
		table.insert(problems, "the frontier needs at least fifteen built waystones")
	end

	local echoSeen: { [string]: boolean } = {}
	for _, site in ECHO_SITES do
		if echoSeen[site.id] then
			table.insert(problems, "duplicate echo site " .. site.id)
		end
		echoSeen[site.id] = true
		if site.id == "" or site.biome == "" then
			table.insert(problems, "an echo site has an empty identity field")
		end
		if not finite(site.position.x) or not finite(site.position.y) or not finite(site.position.z) then
			table.insert(problems, "echo site " .. site.id .. " needs a finite position")
		end
	end
	return problems
end

return Discoveries
