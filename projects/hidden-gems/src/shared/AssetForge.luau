--!strict
-- v59 whole-world asset forge. This module is pure: it reads the generated table and
-- exposes the same seven-point contract to the server, the client and the headless specs.
-- The Hero view in every entry is absolute ground truth over its turnaround or exploded
-- view. No runtime code may invent a visual asset that is absent from this catalog.

local Data = require("./AssetForgeData") :: { any }

export type Mesh = {
	kind: string,
	width: number,
	height: number,
	depth: number,
	colors: { { number } },
	features: { string },
	meshable: boolean,
}

export type Entry = {
	id: string,
	family: string,
	source: string,
	name: string,
	runtime: string,
	role: string,
	tags: { string },
	hero: string,
	turnaround: string,
	exploded: string,
	overview: string,
	proportions: string,
	parts: number,
	palette: string,
	glow: string,
	motion: string,
	conflict: string,
	collision: string,
	lod: string,
	pivot: string,
	mesh: Mesh,
}

local REQUIRED_STRINGS: { string } = {
	"id",
	"family",
	"source",
	"name",
	"runtime",
	"role",
	"hero",
	"turnaround",
	"exploded",
	"overview",
	"proportions",
	"palette",
	"glow",
	"motion",
	"conflict",
	"collision",
	"lod",
	"pivot",
}

local REQUIRED_FAMILIES = {
	"gem",
	"card",
	"muse",
	"creature",
	"boss",
	"character",
	"machine",
	"tool",
	"place",
	"structure",
}

local MINIMUM_COVERAGE: { [string]: number } = {
	gems = 21,
	creatures = 10,
	characters = 14,
	machines = 7,
	tools = 11,
	places = 21,
	structures = 8,
	cards = 12,
	muses = 12,
}

local AssetForge = {}

function AssetForge.all(): { Entry }
	return Data
end

function AssetForge.count(): number
	return #Data
end

function AssetForge.by_id(id: string): Entry?
	for _, entry in Data do
		if entry.id == id then
			return entry
		end
	end
	return nil
end

function AssetForge.by_family(family: string): { Entry }
	local found: { Entry } = {}
	for _, entry in Data do
		if entry.family == family then
			table.insert(found, entry)
		end
	end
	return found
end

function AssetForge.families(): { string }
	local counts: { [string]: boolean } = {}
	for _, family in REQUIRED_FAMILIES do
		counts[family] = true
	end
	for _, entry in Data do
		counts[entry.family] = true
	end
	local list: { string } = {}
	for family in counts do
		table.insert(list, family)
	end
	table.sort(list)
	return list
end

function AssetForge.coverage(): { [string]: number }
	local result: { [string]: number } = {
		gems = 0,
		creatures = 0,
		characters = 0,
		machines = 0,
		tools = 0,
		places = 0,
		structures = 0,
		cards = 0,
		muses = 0,
	}
	for _, entry in Data do
		if entry.family == "gem" then
			result.gems += 1
		elseif entry.family == "creature" or entry.family == "boss" then
			result.creatures += 1
		elseif entry.family == "character" then
			result.characters += 1
		elseif entry.family == "machine" then
			result.machines += 1
		elseif entry.family == "tool" then
			result.tools += 1
		elseif entry.family == "place" then
			result.places += 1
		elseif entry.family == "structure" then
			result.structures += 1
		elseif entry.family == "card" then
			result.cards += 1
		elseif entry.family == "muse" then
			result.muses += 1
		end
	end
	return result
end

local function finite(value: any): boolean
	return type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge
end

local function colour_ok(value: any): boolean
	if type(value) ~= "table" or #value ~= 3 then
		return false
	end
	for _, channel in value do
		if not finite(channel) or channel < 0 or channel > 255 then
			return false
		end
	end
	return true
end

function AssetForge.validate(): { string }
	local problems: { string } = {}
	if #Data < 100 then
		table.insert(problems, string.format("asset catalog has %d entries; 100 are required", #Data))
	end
	if #Data < 1 then
		return problems
	end

	local seen: { [string]: boolean } = {}
	local familyCount: { [string]: number } = {}
	for _, rawEntry in Data do
		local entry = rawEntry :: Entry
		for _, field: string in REQUIRED_STRINGS do
			local value = (entry :: any)[field]
			if type(value) ~= "string" or string.match(value :: string, "^%s*$") ~= nil then
				table.insert(problems, string.format("%s has empty %s", tostring(entry.id or "?"), field))
			end
		end
		if type(entry.id) ~= "string" or entry.id == "" then
			table.insert(problems, "an entry has no id")
		elseif seen[entry.id] then
			table.insert(problems, "duplicate asset id " .. entry.id)
		else
			seen[entry.id] = true
		end
		if type(entry.parts) ~= "number" or entry.parts < 1 or entry.parts ~= math.floor(entry.parts) then
			table.insert(problems, tostring(entry.id or "?") .. " needs a positive whole parts count")
		end
		if type(entry.family) == "string" then
			familyCount[entry.family] = (familyCount[entry.family] or 0) + 1
		end
		local mesh = entry.mesh
		if type(mesh) ~= "table" then
			table.insert(problems, tostring(entry.id or "?") .. " has no mesh block")
		else
			if type(mesh.kind) ~= "string" or mesh.kind == "" then
				table.insert(problems, tostring(entry.id) .. " has no mesh kind")
			end
			if not finite(mesh.width) or mesh.width <= 0
				or not finite(mesh.height) or mesh.height <= 0
				or not finite(mesh.depth) or mesh.depth <= 0
			then
				table.insert(problems, tostring(entry.id) .. " has invalid mesh dimensions")
			end
			if type(mesh.colors) ~= "table" or #mesh.colors < 1 then
				table.insert(problems, tostring(entry.id) .. " has no mesh colours")
			else
				for _, colour in mesh.colors do
					if not colour_ok(colour) then
						table.insert(problems, tostring(entry.id) .. " has a bad mesh colour")
					end
				end
			end
			if type(mesh.features) ~= "table" then
				table.insert(problems, tostring(entry.id) .. " has no mesh feature list")
			end
			if type(mesh.meshable) ~= "boolean" then
				table.insert(problems, tostring(entry.id) .. " has no meshable flag")
			end
		end
	end

	for _, family in REQUIRED_FAMILIES do
		if (familyCount[family] or 0) == 0 then
			table.insert(problems, "missing required family " .. family)
		end
	end
	local coverage = AssetForge.coverage()
	for key, minimum in pairs(MINIMUM_COVERAGE) do
		local actual = coverage[key] or 0
		if actual < minimum then
			table.insert(problems, string.format("coverage %s is %d; expected at least %d", key, actual, minimum))
		end
	end
	if (coverage.gems or 0) ~= 21 then
		table.insert(problems, string.format("expected 21 gems (12 Atlas + 6 marine + 3 Ignis), got %d", coverage.gems))
	end
	if (coverage.cards or 0) ~= 12 then
		table.insert(problems, "expected 12 living-gem cards")
	end
	if (coverage.muses or 0) ~= 12 then
		table.insert(problems, "expected 12 living-gem Muses")
	end
	if (coverage.creatures or 0) ~= 10 then
		table.insert(problems, "expected 6 wildlife, 3 mythicals and the Warden")
	end
	if (coverage.characters or 0) ~= 14 then
		table.insert(problems, "expected 3 crew, 3 wayfarers and 8 abyss NPCs")
	end
	if (coverage.machines or 0) ~= 7 then
		table.insert(problems, "expected 7 vehicles")
	end
	if (coverage.tools or 0) ~= 11 then
		table.insert(problems, "expected 6 utility tools and 5 pickaxe tiers")
	end
	if (coverage.places or 0) ~= 21 then
		table.insert(problems, "expected 7 islands, ocean, Skyreach, 6 zones, 3 Cinder tiers and 3 expeditions")
	end
	if (coverage.structures or 0) ~= 8 then
		table.insert(problems, "expected 8 abyss structures")
	end
	return problems
end

return AssetForge
