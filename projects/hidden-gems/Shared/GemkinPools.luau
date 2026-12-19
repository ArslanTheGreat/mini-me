--!nonstrict
-- ReplicatedStorage/Shared/GemkinPools
-- Pass 182: where a Gemkin copy comes from. A pool is the ore kind crossed with the ore tier (its Quality I..V)
-- crossed with the floor. A copy drops only when all three match a row below, so a Deep ore on floor 2 can give
-- a girl that a Star ore never can, and Mica never comes out of a floor 2 ore.
-- The server roll (OreRevamp) and the guidebook (GemkinGuidebook) both read this one table.
--
-- Floors: 0 is the BETA town and the grassy fields, 1 the shallow caves, 2 the deep caverns. Later maps add 3
-- and up. A girl may sit on more than one floor, never on a floor shallower than her tier allows:
--   tier 1 - floor 0 and deeper;  tier 2 - floor 1 and deeper;  tier 3 - floor 2 only;  tier 4 and 5 - no row.
-- A weight is relative inside its row. The word the guidebook shows follows the weight's share of the row:
--   30 per cent or more frequent, 10 or more occasional, 3 or more scarce, below that exceptional.
-- The word is the girl's share of her row, never her own rarity, so no one reads it as a rarity label.

local Config = require(script.Parent.Config)
local Roster = require(script.Parent.Roster)
-- The HOL/LM tree has no Shared.GemkinMining module; Roster already carries girl.mining.
local GemkinMining = {}
local miningModule = script.Parent:FindFirstChild("GemkinMining")
if miningModule then
	local ok, mod = pcall(require, miningModule)
	if ok and type(mod) == "table" then
		GemkinMining = mod
	end
end

local Pools = {}

-- PASS: the row key carries the map and the volume. A row registered for one map can never be read in a
-- place that does not name that map, and a node outside a volume falls back to the open row.
local MAP = Config.mapName
	or (Config.maps and Config.maps[game.PlaceId])
	or (Config.economy and Config.economy.oreMap)
	or "*"

-- the shallowest floor a girl of each tier may sit on
Pools.minFloor = { 0, 1, 2, 4, 4 }

-- PASS 188: a girl may also stop at a floor. Mica is the free first Gemkin and she stays on floors 0 and 1, so
-- no deep cavern row carries her.
Pools.maxFloor = { mica = 1 }

-- The 72 nodes in Workspace.HG_Ores carry their kind in the name (HG_Ore_<kind>_<nn>) and their tier in the
-- Quality attribute. This table only says who a matching node may give; it never changes a hit, a break or a
-- respawn.

-- PASS 193: the grade of the ore opens the bands it may give. A grade I ore gives Common and a little
-- Uncommon; grade II adds Rare and a trace of Epic; grade III makes Epic proper; grade IV opens Legendary;
-- grade V opens Mythical and Diamond. A row that names a girl outside its grade drops her with a warning.
Pools.rarityWeight = { Common = 1000, Uncommon = 392, Rare = 154, Epic = 60, Legendary = 23, Mythical = 9, Diamond = 3 }

Pools.gradeBands = {
	[1] = { Common = true, Uncommon = true },
	[2] = { Common = true, Uncommon = true, Rare = true, Epic = true },
	[3] = { Common = true, Uncommon = true, Rare = true, Epic = true },
	[4] = { Common = true, Uncommon = true, Rare = true, Epic = true, Legendary = true },
	[5] = { Common = true, Uncommon = true, Rare = true, Epic = true, Legendary = true, Mythical = true, Diamond = true },
}

-- PASS 193: one family per area. A girl of the favoured family weighs 2.5 times her rarity weight in that
-- area, so the same ore gives a different mix in different parts of the map.
Pools.areas = { "gate", "fields", "caves", "road", "trail", "deep" }
Pools.areaFavour = { gate = "Radiant", fields = "Gale", caves = "Ember", road = "Tide", trail = "Verdant", deep = "Umbra" }
Pools.areaFactor = 2.5

-- PASS 195: every row spends the same weight budget. A grade I row has four girls (Common and Uncommon
-- only) where a grade II row has eight, so its weights summed to 2,784 instead of 3,212 and its girls came
-- out 13 to 21 per cent faster than the doubled target. The spare weight is the share of a roll that finds
-- nobody, so a short row can no longer hand out its girls faster than a full one.
Pools.rowWeight = 2 * (Pools.rarityWeight.Common + Pools.rarityWeight.Uncommon + Pools.rarityWeight.Rare + Pools.rarityWeight.Epic)

-- the area an ore stands in: the deep cavern by its region or floor, a cave mouth by its region, and the
-- rest by how far east it sits along the ore route.
function Pools.areaOf(node)
	if typeof(node) ~= "Instance" then
		return "road"
	end
	local region = node:GetAttribute("Region")
	if region == "DeepCavern" then
		return "deep"
	end
	if Pools.floorOf(node) == 2 then
		return "deep"
	end
	if region == "ShallowCave" then
		return "caves"
	end
	local okPivot, pivot = pcall(function()
		return node:GetPivot()
	end)
	if not okPivot or typeof(pivot) ~= "CFrame" then
		return "road"
	end
	local x = pivot.Position.X
	if x < 5200 then
		return "gate"
	elseif x < 5800 then
		return "fields"
	elseif x < 6300 then
		return "road"
	end
	return "trail"
end



local ROWS = {
	-- PASS 194: balanced shape. Each band holds two girls, so no band is crushed by a crowd of Commons.
	-- Grade windows and floor windows as before; weights come from rarity only. Each row takes the area it
	-- stands in into account by including a girl of that area's family in every band where one fits.

	{ floor = 0, kind = "Gem", tier = 1, girls = { "wren", "mica", "june", "bess" } },

	{ floor = 1, kind = "Shard", tier = 1, girls = { "peg", "hild", "fen", "mara" } },

	{ floor = 1, kind = "Gem", tier = 2, girls = { "greta", "tavi", "bess", "kit", "letty", "nell", "cass", "lune" } },

	{ floor = 1, kind = "Seam", tier = 2, girls = { "peg", "ede", "fen", "tobit", "pippa", "wrenna", "cass", "lune" } },

	{ floor = 1, kind = "Shard", tier = 2, girls = { "ria", "ede", "kit", "mira", "tove", "bree", "lune", "cass" } },

	{ floor = 1, kind = "Cluster", tier = 2, girls = { "coby", "sook", "tobit", "pip", "nell", "wrenna", "cass", "lune" } },

	{ floor = 1, kind = "Outcrop", tier = 2, girls = { "anwe", "ivo", "june", "mara", "pippa", "letty", "lune", "cass" } },

	{ floor = 1, kind = "Star", tier = 2, girls = { "nan", "anwe", "june", "pip", "bree", "tove", "lune", "cass" } },

	{ floor = 1, kind = "Unique", tier = 2, girls = { "sook", "ria", "mara", "mira", "wrenna", "nell", "cass", "lune" } },

	{ floor = 2, kind = "Gem", tier = 2, girls = { "elska", "tavi", "lyn", "tobit", "sera", "letty", "ysolde", "cass" } },

	{ floor = 2, kind = "Deep", tier = 2, girls = { "elska", "ivo", "lyn", "fen", "sera", "bree", "dora", "lune" } },

	{ floor = 2, kind = "Shard", tier = 2, girls = { "elska", "nan", "lyn", "ode", "sera", "tove", "ysolde", "dora" } },

}

local function wordFor(share)
	if type(share) ~= "number" or share ~= share or math.abs(share) == math.huge then
		return "exceptional"
	end
	if share >= 0.30 then
		return "frequent"
	end
	if share >= 0.10 then
		return "occasional"
	end
	if share >= 0.03 then
		return "scarce"
	end
	return "exceptional"
end

function Pools.keyFor(map, floor, kind, tier, zone)
	if type(floor) ~= "number" or floor ~= floor or math.abs(floor) == math.huge then
		floor = 0
	end
	if type(tier) ~= "number" or tier ~= tier or math.abs(tier) == math.huge then
		tier = 0
	end
	if type(map) ~= "string" then
		map = "*"
	end
	if type(kind) ~= "string" then
		kind = ""
	end
	if type(zone) ~= "string" then
		zone = "*"
	end
	return string.format("%s|%d|%s|%d|%s", map or "*", floor, kind, tier, zone or "*")
end

Pools.rows = {}

Pools.byKey = {}

for _, spec in ipairs(ROWS) do
	local kept, total, seen = {}, 0, {}
	for _, id in ipairs(spec.girls) do
		local girl = Roster.byId[id]
		local mining = GemkinMining[id] or (girl and girl.mining)
		local tier = mining and mining.tier
		local rarity = mining and mining.rarity
		local least, most = 0, Pools.maxFloor[id]
		if tier then least = Pools.minFloor[tier] or 0 end
		local bands = Pools.gradeBands[spec.tier]
		if not girl then
			warn(string.format("GemkinPools: no girl %q in Roster (floor %d, %s %d)", tostring(id), spec.floor, spec.kind, spec.tier))
		elseif not tier or not rarity then
			warn(string.format("GemkinPools: %q has no mining tier (floor %d, %s %d)", id, spec.floor, spec.kind, spec.tier))
		elseif spec.floor < least or (most and spec.floor > most) then
			warn(string.format("GemkinPools: %q cannot sit on floor %d (%s %d)", id, spec.floor, spec.kind, spec.tier))
		elseif not bands or not bands[rarity] then
			warn(string.format("GemkinPools: %q is %s and grade %d does not open that band (%s %d)", id, rarity, spec.tier, spec.kind, spec.tier))
		elseif not seen[id] then
			seen[id] = true
			local weight = Pools.rarityWeight[rarity] or 1
			total += weight
			table.insert(kept, { id = id, girl = girl, rarity = rarity, weight = weight })
		end
	end
	local row = { floor = spec.floor, kind = spec.kind, tier = spec.tier, girls = {}, total = total }
	local running = 0
	for _, entry in ipairs(kept) do
		running += entry.weight
		local share = if total > 0 then entry.weight / total else 0
		table.insert(row.girls, {
			id = entry.id,
			name = entry.girl.name,
			family = entry.girl.family,
			rarity = entry.rarity,
			weight = entry.weight,
			share = share,
			word = wordFor(share),
			upto = running / math.max(total, 1),
		})
	end
	table.insert(Pools.rows, row)
	Pools.byKey[Pools.keyFor("*", row.floor, row.kind, row.tier, "*")] = row
end

-- MAP ROWS: a row may belong to one map and to one volume of it. Each map girl joins every open row
-- of her own tier and floor inside her volume, at the share below, so she is narrow but not hopeless.
Pools.mapGirls = {
	HollowLanterns = {
		{ id = "tamwick", zones = { LanternGrotto = true }, floors = { [1] = true, [2] = true }, tier = 2, share = 0.18 },
		{ id = "nessagill", zones = { ColonnadeHall = true }, floors = { [2] = true }, tier = 2, share = 0.18 },
		{ id = "orieltallow", zones = { Shrine = true }, floors = { [2] = true }, tier = 3, share = 0.18 },
	},
}

for map, specs in Pools.mapGirls do
	if map ~= MAP then
		continue
	end
	for _, spec in ipairs(specs) do
		local girl = Roster.byId[spec.id]
		local mining = GemkinMining[spec.id] or (girl and girl.mining)
		if not (girl and mining) then
			warn("GemkinPools: map row girl " .. tostring(spec.id) .. " is not in the Roster")
		else
			for _, row in ipairs(Pools.rows) do
				local matches = spec.floors[row.floor] and row.tier == spec.tier and #row.girls > 0
					local fallback = spec.floors[row.floor] and row.tier == spec.tier - 1 and #row.girls > 0
					if matches or fallback then
					local copy = { floor = row.floor, kind = row.kind, tier = row.tier, girls = {}, total = 0, map = map }
					local baseTotal = 0
					for _, entry in ipairs(row.girls) do
						baseTotal += entry.weight
						table.insert(copy.girls, { id = entry.id, name = entry.name, family = entry.family, rarity = entry.rarity, weight = entry.weight, share = entry.share, word = entry.word })
					end
					local share = math.clamp(spec.share or 0.18, 0.02, 0.6)
					local weight = baseTotal * share / (1 - share)
					table.insert(copy.girls, { id = spec.id, name = girl.name, family = girl.family, rarity = mining.rarity, weight = weight, share = share, word = wordFor(share) })
					copy.total = baseTotal + weight
					for zone in pairs(spec.zones) do
						local key = Pools.keyFor(map, row.floor, row.kind, spec.tier, zone)
						if matches or not Pools.byKey[key] then
							Pools.byKey[key] = copy
						end
					end
				end
			end
		end
	end
end
Pools.kinds = { Outcrop = true, Cluster = true, Seam = true, Gem = true, Shard = true, Star = true, Deep = true, Unique = true }

-- the kind lives in the node name: HG_Ore_<kind>_<nn>, and HG_Ore_Unique_Waterfall
function Pools.kindOf(node)
	if typeof(node) ~= "Instance" then
		return nil
	end
	local kind = string.match(node.Name, "^HG_Ore_(%a+)_")
	if kind and Pools.kinds[kind] then
		return kind
	end
	return nil
end

-- Every kind of ore a volume holds must be able to read its map girl, because the open rows only name the
-- kinds the older maps use. This fills the missing kinds with the union of the floor's open rows.
for map, specs in Pools.mapGirls do
	if map ~= MAP then
		continue
	end
	for _, spec in ipairs(specs) do
		local girl = Roster.byId[spec.id]
		local mining = GemkinMining[spec.id] or (girl and girl.mining)
		if girl and mining then
			for floor in pairs(spec.floors) do
				local tier = spec.tier
				local sourceTier = nil
				for _, row in ipairs(Pools.rows) do
					if row.floor == floor and #row.girls > 0 and (row.tier == tier or row.tier == tier - 1) then
						if not sourceTier or row.tier > sourceTier then sourceTier = row.tier end
					end
				end
				if sourceTier then
					local girls, seen, baseTotal = {}, {}, 0
					for _, row in ipairs(Pools.rows) do
						if row.floor == floor and row.tier == sourceTier then
							for _, e in ipairs(row.girls) do
								if not seen[e.id] then
									seen[e.id] = true
									baseTotal += e.weight
									table.insert(girls, { id = e.id, name = e.name, family = e.family, rarity = e.rarity, weight = e.weight, share = e.share, word = e.word })
								end
							end
						end
					end
					if #girls > 0 then
						local share = math.clamp(spec.share or 0.18, 0.02, 0.6)
						local weight = baseTotal * share / (1 - share)
						table.insert(girls, { id = spec.id, name = girl.name, family = girl.family, rarity = mining.rarity, weight = weight, share = share, word = wordFor(share) })
						for kind in pairs(Pools.kinds) do
							for zone in pairs(spec.zones) do
								local key = Pools.keyFor(map, floor, kind, tier, zone)
								if not Pools.byKey[key] then
									Pools.byKey[key] = { floor = floor, kind = kind, tier = tier, girls = girls, total = baseTotal + weight, map = map }
								end
							end
						end
					end
				end
			end
		end
	end
end
local FLOOR_OF_REGION = { Surface = 0, ShallowCave = 1, DeepCavern = 2 }

local deepBox
local function deepBounds()
	if deepBox then
		return deepBox.min, deepBox.max
	end
	local folder = workspace:FindFirstChild("HG_DeepCavern")
	local min, max = nil, nil
	if folder then
		min = Vector3.new(math.huge, math.huge, math.huge)
		max = Vector3.new(-math.huge, -math.huge, -math.huge)
		for _, part in folder:GetDescendants() do
			if part:IsA("BasePart") then
				local p, h = part.Position, part.Size / 2
				min = Vector3.new(math.min(min.X, p.X - h.X), math.min(min.Y, p.Y - h.Y), math.min(min.Z, p.Z - h.Z))
				max = Vector3.new(math.max(max.X, p.X + h.X), math.max(max.Y, p.Y + h.Y), math.max(max.Z, p.Z + h.Z))
			end
		end
	end
	deepBox = { min = min, max = max }
	return min, max
end

-- The floor an ore node belongs to. Its Region tag wins when it has one; a node with no tag is deep when it
-- sits in the deep caverns or under the deep line, and otherwise open air above the fields or a cave below them.
function Pools.floorOf(node)
	if typeof(node) ~= "Instance" then
		return nil
	end
	local region = node:GetAttribute("Region")
	if region and FLOOR_OF_REGION[region] ~= nil then
		return FLOOR_OF_REGION[region]
	end
	local okPivot, pivot = pcall(function()
		return node:GetPivot()
	end)
	if not okPivot or typeof(pivot) ~= "CFrame" then
		return nil
	end
	local p = pivot.Position
	local min, max = deepBounds()
	if min and p.X >= min.X and p.X <= max.X and p.Y >= min.Y and p.Y <= max.Y and p.Z >= min.Z and p.Z <= max.Z then
		return 2
	end
	local economy = Config.economy
	if economy and economy.deepY and p.Y <= economy.deepY then
		return 2
	end
	if Pools.kindOf(node) == "Deep" then
		return 2
	end
	local rules = Config.Gemkin and Config.Gemkin.guidebook
	local openAir = (rules and rules.openAirY) or 40
	if p.Y >= openAir then
		return 0
	end
	return 1
end

function Pools.find(floor, kind, tier, map, zone)
	if type(floor) ~= "number" or type(kind) ~= "string" or type(tier) ~= "number" then
		return nil
	end
	if floor ~= floor or math.abs(floor) == math.huge or tier ~= tier or math.abs(tier) == math.huge then
		return nil
	end
	local m = map or "*"
	if zone then
		local exact = Pools.byKey[Pools.keyFor(m, floor, kind, tier, zone)]
		if exact then
			return exact
		end
	end
	local anyZone = Pools.byKey[Pools.keyFor(m, floor, kind, tier, "*")]
	if anyZone then
		return anyZone
	end
	return Pools.byKey[Pools.keyFor("*", floor, kind, tier, "*")]
end

-- the row an ore node reads, or nil when this kind and tier give nothing on this floor
function Pools.rowFor(node)
	if typeof(node) ~= "Instance" then
		return nil
	end
	local kind = Pools.kindOf(node)
	if not kind then
		return nil
	end
	return Pools.find(Pools.floorOf(node), kind, node:GetAttribute("Quality"), MAP, node:GetAttribute("Zone"))
end

-- one girl id, or nil. Server only: OreRevamp calls this, the client never does.
function Pools.roll(node)
	local row = Pools.rowFor(node)
	if not row or #row.girls == 0 then
		return nil
	end
	local favour = Pools.areaFavour[Pools.areaOf(node)]
	local factor = Pools.areaFactor or 2.5
	local function weighted(entry)
		if favour and entry.family == favour then
			return entry.weight * factor
		end
		return entry.weight
	end
	local total = 0
	for _, entry in ipairs(row.girls) do
		total += weighted(entry)
	end
	if total <= 0 then
		return nil
	end
	-- PASS 195: pad a short row up to the row budget, so her share is the same in every row shape
	if total < (Pools.rowWeight or 0) then
		total = Pools.rowWeight
	end
	local x = math.random() * total
	local running = 0
	for _, entry in ipairs(row.girls) do
		running += weighted(entry)
		if x <= running then
			return entry.id
		end
	end
	-- PASS 195: the spare weight is a roll that finds nobody, so it must not fall through to the last girl
	return nil
end

return Pools

