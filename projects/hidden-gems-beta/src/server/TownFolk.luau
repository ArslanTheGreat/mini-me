--!nonstrict
-- ServerScriptService/BetaServer/TownFolk
-- NPC pass 1: the nine people of the Wellmouth, built by People.build as stock blocky R6 with a
-- real Humanoid and flat classic catalog clothing. No part-built body, no welded hair, hat, prop
-- or stool, and no name over the head. Names, lines, walk loops and clearance checks stay from
-- pass 48. None of them is targetable, breakable or counted as a creature.
--
-- Public classic catalog clothing (Roblox asset type 11 Shirt / 12 Pants, verified 2026-12-17):
--   Shirts: 6728405745 Merchant +, 80479989846578 Villager +, 15731673609 Tunic +,
--           12814588593 Tunic (+), 987696890 Blacksmith +, 23784268 Miner,
--           6714776044 Tunic, 121992352935793 Blacksmith's Green Apron,
--           112878033548602 Blacksmith's Yellow Apron.
--   Pants:  11199196921 Medieval Pants, 6185594263 Rustic Pants, 4128128295 Black Pants,
--           5346881935 Brown Pants.

local TownFolk = {}
local PeopleModule = script.Parent:WaitForChild("People", 5)
local People = if PeopleModule then require(PeopleModule) else nil

local SKIN = {
	Color3.fromRGB(232, 196, 168),
	Color3.fromRGB(198, 152, 116),
	Color3.fromRGB(150, 106, 74),
	Color3.fromRGB(112, 78, 56),
	Color3.fromRGB(244, 212, 188),
}

local HAIR = {
	Color3.fromRGB(56, 38, 28),
	Color3.fromRGB(96, 60, 36),
	Color3.fromRGB(140, 96, 58),
	Color3.fromRGB(34, 30, 34),
	Color3.fromRGB(178, 140, 96),
	Color3.fromRGB(112, 44, 36),
}

local CLOTH = {
	Color3.fromRGB(198, 84, 72),
	Color3.fromRGB(72, 104, 148),
	Color3.fromRGB(86, 128, 96),
	Color3.fromRGB(206, 158, 84),
	Color3.fromRGB(126, 92, 140),
	Color3.fromRGB(64, 70, 84),
	Color3.fromRGB(214, 206, 190),
}

local HAT = {
	Color3.fromRGB(60, 66, 82),
	Color3.fromRGB(150, 112, 68),
	Color3.fromRGB(190, 176, 150),
	Color3.fromRGB(96, 74, 58),
	Color3.fromRGB(70, 96, 88),
}

local TROUSER = {
	Color3.fromRGB(58, 62, 74),
	Color3.fromRGB(78, 68, 56),
	Color3.fromRGB(64, 72, 90),
	Color3.fromRGB(90, 84, 70),
	Color3.fromRGB(50, 54, 62),
}

local FOLK = {
	{
		id = "shopkeeper",
		name = "Marlow",
		role = "shop",
		area = "shop",
		face = "round",
		x = 4232,
		z = 791,
		look = Vector3.new(4151, 0, 758),
		skin = SKIN[1],
		shirt = CLOTH[2],
		shirtId = 6728405745,
		pantsId = 11199196921,
		trousers = TROUSER[1],
		hair = HAIR[2],
		hairStyle = "short",
		hat = "brim",
		hatColour = HAT[2],
		height = 1.02,
		width = 1.03,
		lines = { "Tools, lanterns and a fair price in Shards.", "Bring EXP. I do not bite.", "A lantern kept dry outlasts the dark." },
	},
	{
		id = "queue_one",
		name = "Ida",
		role = "queue",
		area = "plaza",
		face = "bright",
		x = 4198,
		z = 792,
		look = Vector3.new(4151, 0, 758),
		skin = SKIN[2],
		shirt = CLOTH[4],
		shirtId = 80479989846578,
		pantsId = 6185594263,
		trousers = TROUSER[4],
		hair = HAIR[5],
		hairStyle = "bun",
		hat = "none",
		height = 0.94,
		width = 0.94,
		lines = { "The Cutting House opens early. I queue early.", "The board is slow today, I fear.", "Patience is a miner's first tool." },
	},
	{
		id = "queue_two",
		name = "Nell",
		role = "queue",
		area = "plaza",
		face = "narrow",
		x = 4208,
		z = 798,
		look = Vector3.new(4151, 0, 758),
		skin = SKIN[3],
		shirt = CLOTH[5],
		shirtId = 15731673609,
		pantsId = 11199196921,
		trousers = TROUSER[2],
		hair = HAIR[1],
		hairStyle = "braid",
		hat = "straw",
		hatColour = HAT[3],
		height = 1.08,
		width = 0.96,
		lines = { "One lantern and a handful of EXP.", "The dark is not so bad with light.", "I keep the EXP close to my sleeve." },
	},
	{
		id = "well_keeper",
		name = "Sedge",
		role = "well",
		area = "well",
		face = "round",
		x = 4180,
		z = 768,
		look = Vector3.new(4151, 0, 758),
		skin = SKIN[4],
		shirt = CLOTH[3],
		shirtId = 12814588593,
		pantsId = 4128128295,
		trousers = TROUSER[5],
		hair = HAIR[4],
		hairStyle = "short",
		hat = "hood",
		hatColour = HAT[5],
		height = 1.12,
		width = 1.06,
		lines = { "Shards open the Deep Well.", "Girls come out and stand beside you.", "One Summon is all it takes to wake them." },
	},
	{
		id = "smith",
		name = "Bram",
		role = "forge",
		area = "forge",
		face = "narrow",
		x = 4170,
		z = 785,
		look = Vector3.new(4151, 0, 758),
		skin = SKIN[2],
		shirt = CLOTH[6],
		shirtId = 987696890,
		pantsId = 6185594263,
		trousers = TROUSER[3],
		hair = HAIR[6],
		hairStyle = "short",
		hat = "cap",
		hatColour = HAT[1],
		height = 1.1,
		width = 1.12,
		lines = { "Cut your cores at the bench. I take the rest.", "Good steel remembers the hand.", "Bring a core. I will tell you its worth." },
	},
	{
		id = "walker_one",
		name = "Toby",
		role = "walk",
		area = "street",
		face = "bright",
		speed = 4.2,
		x = 4100,
		z = 778,
		look = Vector3.new(4136, 0, 758),
		skin = SKIN[5],
		shirt = CLOTH[1],
		shirtId = 23784268,
		pantsId = 5346881935,
		trousers = TROUSER[2],
		hair = HAIR[3],
		hairStyle = "short",
		hat = "cap",
		hatColour = HAT[4],
		height = 0.98,
		width = 0.98,
		lines = { "Fine day in Wellmouth. Dry, for once.", "Walk the ring with me if you like.", "The ring keeps the town honest." },
		loop = {
			Vector3.new(4100, 0, 778),
			Vector3.new(4126, 0, 778),
			Vector3.new(4126, 0, 794),
			Vector3.new(4100, 0, 794),
		},
	},
	{
		id = "walker_two",
		name = "Rowe",
		role = "walk",
		area = "street",
		face = "round",
		speed = 4.9,
		x = 4034,
		z = 764,
		look = Vector3.new(4044, 0, 798),
		skin = SKIN[1],
		shirt = CLOTH[3],
		shirtId = 6714776044,
		pantsId = 5346881935,
		trousers = TROUSER[4],
		hair = HAIR[6],
		hairStyle = "braid",
		hat = "straw",
		hatColour = HAT[2],
		height = 1.04,
		width = 0.95,
		lines = { "The falls are loud over Wellmouth today.", "You hear them in the seams below.", "I walk where the spray cannot reach." },
		loop = {
			Vector3.new(4034, 0, 764),
			Vector3.new(4076, 0, 764),
			Vector3.new(4076, 0, 780),
			Vector3.new(4034, 0, 780),
		},
	},
	{
		id = "sweeper",
		name = "Pip",
		role = "sweep",
		area = "plaza",
		face = "narrow",
		x = 4176,
		z = 798,
		look = Vector3.new(4156, 0, 758),
		skin = SKIN[3],
		shirt = CLOTH[4],
		shirtId = 121992352935793,
		pantsId = 5346881935,
		trousers = TROUSER[1],
		hair = HAIR[5],
		hairStyle = "bun",
		hat = "none",
		height = 0.9,
		width = 0.92,
		lines = { "I keep this Wellmouth street clean. Me.", "Mind the boots. I just swept.", "Dust in the seams hides a good shine." },
	},
	{
		id = "sitter",
		name = "Ottilie",
		role = "sit",
		area = "plaza",
		face = "bright",
		x = 4218,
		z = 786,
		look = Vector3.new(4069, 0, 798),
		skin = SKIN[5],
		shirt = CLOTH[5],
		shirtId = 112878033548602,
		pantsId = 5346881935,
		trousers = TROUSER[2],
		hair = HAIR[3],
		hairStyle = "long",
		hat = "hood",
		hatColour = HAT[5],
		height = 0.96,
		width = 0.94,
		lines = { "Good spot to watch the Deep Well.", "The stones are warm. Sit if you like.", "The Deep Well can wait until dusk." },
	},
}

local function finite(value: any): boolean
	return type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge
end

-- Pass 47 rounds 16/17: every folk carries the same clean display copy on the name tag and talk header.
local FOLK_NAMES = {
	shopkeeper = "Marlow",
	queue_one = "Ida",
	queue_two = "Nell",
	well_keeper = "Sedge",
	smith = "Bram",
	walker_one = "Toby",
	walker_two = "Rowe",
	sweeper = "Pip",
	sitter = "Ottilie",
}

local function cleanCopy(cfg): string
	local raw = nil
	pcall(function()
		raw = cfg and cfg.name
	end)
	if type(raw) == "string" then
		pcall(function()
			raw = string.gsub(raw, "^Person_", "")
			raw = string.gsub(raw, "^Girl_", "")
			raw = string.gsub(raw, "_", " ")
			raw = string.match(raw, "^%s*(.-)%s*$") or ""
		end)
	else
		raw = ""
	end
	if raw == nil or raw == "" then
		local id = nil
		pcall(function()
			id = cfg and cfg.id
		end)
		if type(id) == "string" then
			id = string.match(id, "^%s*(.-)%s*$") or id
			raw = FOLK_NAMES[id] or ""
		end
	end
	if type(raw) ~= "string" or raw == "" then
		return "Villager"
	end
	pcall(function()
		raw = string.gsub(raw, "(%a)([%a']*)", function(head, tail)
			return string.upper(head) .. string.lower(tail)
		end)
	end)
	return raw
end

local function floorAt(x: number, z: number, fromY: number): number?
	if type(x) ~= "number" or type(z) ~= "number" or type(fromY) ~= "number" then
		return nil
	end
	if x ~= x or z ~= z or fromY ~= fromY then
		return nil
	end
	if math.abs(x) == math.huge or math.abs(z) == math.huge or math.abs(fromY) == math.huge then
		return nil
	end
	-- Pass 31 round 10: guard raycast params creation inside pcall.
	local okParams, params = pcall(function()
		local params = RaycastParams.new()
		params.FilterType = Enum.RaycastFilterType.Exclude
		return params
	end)
	if not okParams or not params then
		return nil
	end
	-- Pass 25 round 13: guard the TownFolk folder lookup inside pcall.
	local okFolkFolder, folkFolder = pcall(function()
		local folkFolder = workspace:FindFirstChild("TownFolk")
		return folkFolder
	end)
	if not okFolkFolder then
		folkFolder = nil
	end
	-- Pass 31 round 10: guard the raycast params field writes inside pcall.
	pcall(function()
		params.FilterDescendantsInstances = if folkFolder then { folkFolder } else {}
		params.RespectCanCollide = true
		params.IgnoreWater = true
	end)
	-- Pass 21 round 14: guard the floor raycast so a bad workspace cannot stop placement.
	local okRay, hit = pcall(function()
		return workspace:Raycast(Vector3.new(x, fromY, z), Vector3.new(0, -60, 0), params)
	end)
	if not okRay then
		-- Pass 43 round 13: guard the floor raycast fallback clear inside pcall.
		pcall(function()
			hit = nil
		end)
	end
	if not hit then
		return nil
	end
	-- Pass 18 round 11: read the hit Position inside pcall.
	local okPos, pos = pcall(function()
		return hit.Position
	end)
	if not okPos or not pos then
		return nil
	end
	-- Pass 24 round 13: guard the hit Position Y read inside pcall.
	local okY, y = pcall(function()
		local y = pos.Y
		return y
	end)
	if not okY then
		y = nil
	end
	if type(y) ~= "number" or y ~= y or math.abs(y) == math.huge then
		return nil
	end
	-- Pass 45 round 14: reject steep hits so nobody is placed on a wall edge or prop side.
	local okNormal, normal = pcall(function()
		return hit.Normal
	end)
	if okNormal and normal ~= nil then
		local okNormalY, ny = pcall(function()
			return normal.Y
		end)
		if okNormalY and type(ny) == "number" and ny < 0.7 then
			return nil
		end
	end
	return y
end

local function clearAt(x: number, y: number, z: number): boolean
	if type(x) ~= "number" or type(y) ~= "number" or type(z) ~= "number" then
		return false
	end
	if x ~= x or y ~= y or z ~= z then
		return false
	end
	if math.abs(x) == math.huge or math.abs(y) == math.huge or math.abs(z) == math.huge then
		return false
	end
	-- Pass 31 round 11: guard overlap params creation inside pcall.
	local okParams, params = pcall(function()
		local params = OverlapParams.new()
		params.FilterType = Enum.RaycastFilterType.Exclude
		return params
	end)
	if not okParams or not params then
		return false
	end
	-- Pass 25 round 14: guard the TownFolk folder lookup inside pcall.
	local okFolkFolder, folkFolder = pcall(function()
		local folkFolder = workspace:FindFirstChild("TownFolk")
		return folkFolder
	end)
	if not okFolkFolder then
		folkFolder = nil
	end
	-- Pass 31 round 11: guard the overlap params field write inside pcall.
	pcall(function()
		params.FilterDescendantsInstances = if folkFolder then { folkFolder } else {}
	end)
	-- Pass 21 round 15: guard the overlap query so a bad workspace fails closed.
	local okBox, parts = pcall(function()
		return workspace:GetPartBoundsInBox(CFrame.new(x, y + 2.8, z), Vector3.new(4.2, 4.8, 4.2), params)
	end)
	if not okBox then
		-- Pass 43 round 14: guard the overlap fallback clear inside pcall.
		pcall(function()
			parts = nil
		end)
	end
	-- Pass 18 round 12: a non-table overlap result fails closed.
	if type(parts) ~= "table" then
		return false
	end
	for _, part in ipairs(parts) do
		-- Pass 14 round 6: ignore a non-Instance overlap entry before IsA.
		local okPart, isPart = pcall(function()
			return part:IsA("BasePart")
		end)
		if okPart and isPart then
			-- Pass 15 round 12: read the part fields inside pcall so a malformed part fails closed.
			local okFields, tr, collide = pcall(function()
				return part.Transparency, part.CanCollide
			end)
			if not okFields then
				return false
			end
			-- Pass 46 round 16: a stair tread or thin ramp under the feet is floor, not a blocking prop.
			local okTop, topY = pcall(function()
				return part.Position.Y + part.Size.Y * 0.5
			end)
			local lowGround = okTop and finite(topY) and topY <= y + 0.75
			if not lowGround and okTop and finite(topY) and topY <= y + 3.0 then
				local okThin, thin = pcall(function()
					return type(part.Size.Y) == "number" and part.Size.Y <= 1.2
				end)
				if okThin and thin then
					lowGround = true
				end
			end
			if not (okTop and finite(topY) and topY <= y + 0.75) then
				if not lowGround then
					if collide or type(tr) ~= "number" or tr ~= tr or math.abs(tr) == math.huge or tr < 1 then
						return false
					end
				end
			end
		end
	end
	return true
end

local doors: { BasePart } = {}
local function cacheDoors()
	-- Pass 42 round 13: guard the doorway cache reset inside pcall.
	pcall(function()
		doors = {}
	end)
	-- Pass 21 round 16: guard the descendant scan for doorways.
	local okList, list = pcall(function()
		return workspace:GetDescendants()
	end)
	if not okList or type(list) ~= "table" then
		-- Pass 34 round 06: guard the door log print inside pcall.
		pcall(function()
			print(string.format("[Folk] %d doorways on record", #doors))
		end)
		return
	end
	for _, d in ipairs(list) do
		-- Pass 15 round 11: guard descendant IsA inside pcall so a malformed entry is skipped.
		local okPart, isPart = pcall(function()
			return d:IsA("BasePart")
		end)
		if okPart and isPart then
			-- Pass 17 round 5: reject a non-string door Name before lowering it.
			-- Pass 23 round 18: guard the door Name read inside pcall.
			local okDoorName, rawName = pcall(function()
				local rawName = d.Name
				return rawName
			end)
			if not okDoorName then
				rawName = nil
			end
			if type(rawName) == "string" then
				-- Pass 33 round 12: guard the door name lower call inside pcall.
				local okLower, label = pcall(function()
					local label = string.lower(rawName)
					return label
				end)
				if okLower and type(label) == "string" and string.find(label, "door", 1, true) then
					-- Pass 34 round 07: guard the door insert inside pcall.
					pcall(function()
						table.insert(doors, d)
					end)
				end
			end
		end
	end
	-- Pass 34 round 06: guard the door log print inside pcall.
	pcall(function()
		print(string.format("[Folk] %d doorways on record", #doors))
	end)
end

local function nearestDoorway(pos: Vector3): (string, number)
	local best, bestDist = "none", 1e9
	local px, pz = nil, nil
	local ok, x, z = pcall(function()
		return pos.X, pos.Z
	end)
	if ok then
		-- Pass 41 round 15: guard the door position copy inside pcall.
		pcall(function()
			px, pz = x, z
		end)
	end
	if type(px) == "number" and type(pz) == "number" and finite(px) and finite(pz) then
		for _, d in ipairs(doors) do
			-- Pass 16 round 5: guard the door Parent read inside pcall.
			local okParent, alive = pcall(function()
				return d.Parent
			end)
			if okParent and alive then
				-- Pass 14 round 7: read the door Position inside pcall so a malformed door is skipped.
				local okPos, here = pcall(function()
					return d.Position
				end)
				if okPos and here and finite(here.X) and finite(here.Y) and finite(here.Z) then
					-- Pass 42 round 15: guard the nearest doorway delta and distance math inside pcall.
					local okDelta, dx, dz, dist = pcall(function()
						local dx, dz = here.X - px, here.Z - pz
						local dist = math.sqrt(dx * dx + dz * dz)
						return dx, dz, dist
					end)
					if not okDelta then
						dx, dz, dist = 0, 0, 1e9
					end
					if dist < bestDist then
						-- Pass 41 round 13: guard the door distance store inside pcall.
						pcall(function()
							bestDist = dist
						end)
						-- Pass 18 round 10: read the door Name inside pcall and keep only a string.
						local okName, doorName = pcall(function()
							return d.Name
						end)
						best = if okName and type(doorName) == "string" then doorName else "none"
					end
				end
			end
		end
	end
	return best, bestDist
end

local function clearOfDoors(x: number, z: number): boolean
	-- Pass 12 round 6: a non-finite query cannot clear a doorway.
	if type(x) ~= "number" or type(z) ~= "number" or x ~= x or z ~= z
		or math.abs(x) == math.huge or math.abs(z) == math.huge then
		return false
	end
	for _, d in ipairs(doors) do
		-- Pass 16 round 6: guard the door Parent read inside pcall.
		local okParent, alive = pcall(function()
			return d.Parent
		end)
		if okParent and alive then
			-- Pass 12 round 7: read Position and Size inside pcall so a malformed door is skipped.
			local ok, pos, size = pcall(function()
				return d.Position, d.Size
			end)
			if ok and pos and size then
				local okFields, px, pz, sx, sz = pcall(function()
					return pos.X, pos.Z, size.X, size.Z
				end)
				if okFields then
					-- Pass 34 round 05: guard the delta subtraction inside pcall.
					local okDelta, dx, dz = pcall(function()
						local dx, dz = px - x, pz - z
						return dx, dz
					end)
					if not okDelta then
						dx, dz = nil, nil
					end
					local span = nil
					if type(sx) == "number" and type(sz) == "number" then
						-- Pass 41 round 14: guard the span max inside pcall.
						pcall(function()
							span = math.max(sx, sz)
						end)
					end
					if type(dx) == "number" and type(dz) == "number" and dx == dx and dz == dz
						and math.abs(dx) ~= math.huge and math.abs(dz) ~= math.huge
						and type(span) == "number" and span == span and math.abs(span) ~= math.huge then
						local clear = math.max(4.5, span * 0.5 + 1.5)
						-- Pass 46 round 15: wide doors need room for the frame plus a full NPC body.
						local bodyClear = math.max(5.5, span * 0.5 + 3.0)
						if bodyClear > clear then
							clear = bodyClear
						end
						if dx * dx + dz * dz < math.max(20.25, clear * clear) then
							return false
						end
					end
				end
			end
		end
	end
	return true
end

local MIN_SPOT = 10

local function farFromOccupied(x: number, z: number, occupied: { any }): boolean
	if type(occupied) ~= "table" then
		return true
	end
	for _, spot in ipairs(occupied or {}) do
		if type(spot) == "table" and type(spot.x) == "number" and type(spot.z) == "number"
			and spot.x == spot.x and spot.z == spot.z
			and math.abs(spot.x) ~= math.huge and math.abs(spot.z) ~= math.huge then
			-- Pass 43 round 15: guard the occupied spot delta math inside pcall.
			local okDelta, dx, dz = pcall(function()
				local dx = x - spot.x
				local dz = z - spot.z
				return dx, dz
			end)
			if not okDelta then
				dx, dz = 0, 0
			end
			if dx * dx + dz * dz < MIN_SPOT * MIN_SPOT then
				return false
			end
		end
	end
	return true
end

local function findSpot(x: number, z: number, occupied: { any }?): (number?, number?)
	if type(x) ~= "number" or type(z) ~= "number" or x ~= x or z ~= z
		or math.abs(x) == math.huge or math.abs(z) == math.huge then
		return nil, nil
	end
	local ring = { { 0, 0 }, { 2.5, 0 }, { -2.5, 0 }, { 0, 2.5 }, { 0, -2.5 }, { 2.5, 2.5 }, { -2.5, 2.5 }, { 2.5, -2.5 }, { -2.5, -2.5 }, { 5, 0 }, { -5, 0 }, { 0, 5 }, { 0, -5 }, { 7.5, 0 }, { -7.5, 0 }, { 0, 7.5 }, { 0, -7.5 }, { 7.5, 7.5 }, { -7.5, 7.5 }, { 7.5, -7.5 }, { -7.5, -7.5 }, { 10, 0 }, { -10, 0 }, { 0, 10 }, { 0, -10 }, { 10, 10 }, { -10, 10 }, { 10, -10 }, { -10, -10 }, 		{ 12.5, 0 }, { -12.5, 0 }, { 0, 12.5 }, { 0, -12.5 }, { 12.5, 12.5 }, { -12.5, 12.5 }, { 12.5, -12.5 }, { -12.5, -12.5 },
		-- Pass 20 round 17: outer ring reaches 15 studs so a crowded street still gets every person placed.
		{ 15, 0 }, { -15, 0 }, { 0, 15 }, { 0, -15 }, { 15, 15 }, { -15, 15 }, { 15, -15 }, { -15, -15 },
		-- Pass 45 round 17: extra outer ring reaches 20 studs so a crowded plaza still seats everyone.
		{ 17.5, 0 }, { -17.5, 0 }, { 0, 17.5 }, { 0, -17.5 }, { 17.5, 17.5 }, { -17.5, 17.5 }, { 17.5, -17.5 }, { -17.5, -17.5 },
		{ 20, 0 }, { -20, 0 }, { 0, 20 }, { 0, -20 }, { 20, 20 }, { -20, 20 }, { 20, -20 }, { -20, -20 },
		-- Pass 46 round 14: crowded spots keep searching out to 30 studs so everyone still gets a seat.
		{ 22.5, 0 }, { -22.5, 0 }, { 0, 22.5 }, { 0, -22.5 }, { 22.5, 22.5 }, { -22.5, 22.5 }, { 22.5, -22.5 }, { -22.5, -22.5 },
		{ 25, 0 }, { -25, 0 }, { 0, 25 }, { 0, -25 }, { 25, 25 }, { -25, 25 }, { 25, -25 }, { -25, -25 },
		{ 27.5, 0 }, { -27.5, 0 }, { 0, 27.5 }, { 0, -27.5 }, { 27.5, 27.5 }, { -27.5, 27.5 }, { 27.5, -27.5 }, { -27.5, -27.5 },
		{ 30, 0 }, { -30, 0 }, { 0, 30 }, { 0, -30 }, { 30, 30 }, { -30, 30 }, { 30, -30 }, { -30, -30 } }
	for _, off in ipairs(ring) do
		-- Pass 44 round 13: guard the ring offset position math inside pcall.
		local okSpotPos, cx, cz = pcall(function()
			local cx, cz = x + off[1], z + off[2]
			return cx, cz
		end)
		if not okSpotPos then
			cx, cz = x, z
		end
		-- Pass 30 round 17: guard the floorAt call in findSpot inside pcall.
		local okFy, fy = pcall(floorAt, cx, cz, 20)
		if not okFy then
			fy = nil
		end
		-- Pass 32 round 13: guard the clearAt call in findSpot inside pcall.
		local okSpotClear, spotClear = pcall(clearAt, cx, fy, cz)
		-- Pass 32 round 14: guard the clearOfDoors call in findSpot inside pcall.
		local okSpotDoor, spotDoor = pcall(function()
			local fn = clearOfDoors(cx, cz)
			return fn
		end)
		-- Pass 33 round 10: guard the farFromOccupied call inside pcall.
		local okFar, farOk = pcall(function()
			local fn = farFromOccupied(cx, cz, occupied or {})
			return fn
		end)
		if fy and okSpotClear and spotClear and okFar and farOk and okSpotDoor and spotDoor then
			return cx, cz
		end
	end
	return nil, nil
end

local MAX_PATH_SAMPLES = 512

local function pathPointOk(point: any): boolean
	if point == nil then
		return false
	end
	local ok, x, y, z = pcall(function()
		return point.X, point.Y, point.Z
	end)
	return ok and finite(x) and finite(y) and finite(z)
end

local function pathSamples(points: { Vector3 })
	local out = {}
	if type(points) ~= "table" or #points < 2 then
		return out
	end
	local step = 4
	for index = 1, #points do
		local a = points[index]
		local b = points[index % #points + 1]
		if not pathPointOk(a) or not pathPointOk(b) then
			return out
		end
		-- Pass 44 round 15: guard the path segment delta and length math inside pcall.
		local okSeg, dx, dz, length = pcall(function()
			local dx, dz = b.X - a.X, b.Z - a.Z
			local length = math.sqrt(dx * dx + dz * dz)
			return dx, dz, length
		end)
		if not okSeg then
			dx, dz, length = 0, 0, 0
		end
		if not finite(length) then
			return out
		end
		local samples = math.ceil(length / step)
		if samples ~= samples or samples == math.huge or samples > MAX_PATH_SAMPLES then
			return out
		end
		-- Pass 40 round 13: guard the sample count floor inside pcall.
		local okSamples, sampleCount = pcall(function()
			samples = math.max(1, samples)
			return samples
		end)
		if okSamples and type(sampleCount) == "number" then
			samples = sampleCount
		else
			samples = 1
		end
		for s = 1, samples - 1 do
			-- Pass 44 round 14: guard the path sample fraction math inside pcall.
			local okT, t = pcall(function()
				local t = s / samples
				return t
			end)
			if not okT or type(t) ~= "number" then
				t = 0
			end
			-- Pass 35 round 08: guard the sample point creation inside pcall.
			local okSample, sample = pcall(function()
				return Vector3.new(a.X + dx * t, a.Y, a.Z + dz * t)
			end)
			if okSample and sample then
				table.insert(out, sample)
			end
		end
	end
	return out
end

local function pathClear(points: { Vector3 }, occupied: { any }): boolean
	if type(points) ~= "table" or #points < 2 then
		return false
	end
	local step = 4
	for index = 1, #points do
		local a = points[index]
		local b = points[index % #points + 1]
		if not pathPointOk(a) or not pathPointOk(b) then
			return false
		end
		local dx, dz = b.X - a.X, b.Z - a.Z
		local length = math.sqrt(dx * dx + dz * dz)
		if not finite(length) then
			return false
		end
		local samples = math.ceil(length / step)
		if samples ~= samples or samples == math.huge or samples > MAX_PATH_SAMPLES then
			return false
		end
		-- Pass 40 round 14: guard the sample count floor inside pcall.
		local okSamples, sampleCount = pcall(function()
			samples = math.max(1, samples)
			return samples
		end)
		if okSamples and type(sampleCount) == "number" then
			samples = sampleCount
		else
			samples = 1
		end
		for s = 0, samples - 1 do
			-- Pass 43 round 16: guard the path sample point math inside pcall.
			local okPoint, t, sx, sz = pcall(function()
				local t = s / samples
				local sx, sz = a.X + dx * t, a.Z + dz * t
				return t, sx, sz
			end)
			if not okPoint then
				t, sx, sz = 0, a.X, a.Z
			end
			-- Pass 30 round 18: guard the floorAt call in pathClear inside pcall.
			local okFy, fy = pcall(floorAt, sx, sz, 20)
			if not okFy then
				fy = nil
			end
			-- Pass 32 round 15: guard the clearAt call in pathClear inside pcall.
			local okPathClear, pathClearOk = pcall(clearAt, sx, fy, sz)
			-- Pass 32 round 16: guard the clearOfDoors call in pathClear inside pcall.
			local okPathDoor, pathDoor = pcall(function()
				local fn = clearOfDoors(sx, sz)
				return fn
			end)
			-- Pass 33 round 11: guard the farFromOccupied call inside pcall.
			local okFar, farOk = pcall(function()
				local fn = farFromOccupied(sx, sz, occupied or {})
				return fn
			end)
			if not fy or not okPathClear or not pathClearOk or not okFar or not farOk or not okPathDoor or not pathDoor then
				return false
			end
		end
	end
	return true
end

local started = false
local builtFolder = nil

function TownFolk.start()
	-- Pass 52 round 05: a late People sibling stops boot quietly instead of a red require error.
	if not People then
		return nil
	end
	-- Pass 11 round 6: a second start keeps the live TownFolk folder instead of destroying the built
	-- rigs and making nine new people under live gear and talk links.
	if started and builtFolder then
		-- Pass 17 round 7: guard the built folder Parent read inside pcall.
		local okParent, alive = pcall(function()
			return builtFolder.Parent
		end)
		if okParent and alive then
			return builtFolder
		end
	end
	started = true
	-- Pass 25 round 15: guard the TownFolk folder lookup on restart inside pcall.
	local okHolder, holder = pcall(function()
		local holder = workspace:FindFirstChild("TownFolk")
		return holder
	end)
	if not okHolder then
		holder = nil
	end
	if holder then
		-- Pass 52 round 06: only a real Folder is replaced; another object named TownFolk stops boot cleanly.
		local okFolder, isFolder = pcall(function()
			return holder:IsA("Folder")
		end)
		if not okFolder or not isFolder then
			return nil
		end
		-- Pass 20 round 14: guard the old folder destroy on a restart.
		pcall(function()
			holder:Destroy()
		end)
	end
	-- Pass 26 round 13: guard creating, naming and attaching the TownFolk folder inside pcall.
	local okMakeHolder = pcall(function()
		holder = Instance.new("Folder")
		holder.Name = "TownFolk"
		holder.Parent = workspace
	end)
	if not okMakeHolder then
		holder = nil
	end
	if not holder then
		return nil
	end
	builtFolder = holder

	-- Pass 27 round 16: guard the door cache call inside pcall.
	pcall(function()
		cacheDoors()
	end)
	local occupied = { { x = 4000, z = 812 } }
	local built = 0

	for pass = 1, 2 do
	for _, cfg in ipairs(FOLK) do
		-- Pass 27 round 17: guard the pass cfg.loop condition inside pcall.
		local okPass, passMatch = pcall(function()
			if (pass == 1) == (cfg.loop ~= nil) then
				return true
			end
			return false
		end)
		if okPass and passMatch then
		-- Pass 26 round 16: guard the cfg coordinate reads inside pcall.
		local okXZ, x, z = pcall(function()
			local x, z = cfg.x, cfg.z
			return x, z
		end)
		if not okXZ then
			continue
		end
		local floorY = nil
		local loopPath = nil
		-- Pass 15 round 13: only a table cfg.loop is iterated.
		if type(cfg.loop) == "table" then
			-- Pass 40 round 15: guard the loop path table init inside pcall.
			pcall(function()
				loopPath = {}
			end)
			local partsText = {}
			for _, wp in ipairs(cfg.loop) do
				-- Pass 13 round 5: refuse a malformed loop waypoint before reading its fields.
				if not pathPointOk(wp) then
					loopPath = nil
					break
				end
				local y = floorAt(wp.X, wp.Z, 20)
				if not y then
					loopPath = nil
					break
				end
				-- Pass 39 round 16: guard the loop path and parts inserts inside pcall.
				pcall(function()
					table.insert(loopPath, Vector3.new(wp.X, y + 3.0, wp.Z))
					table.insert(partsText, string.format("%.0f,%.0f,%.0f", wp.X, y, wp.Z))
				end)
			end
			-- Pass 46 round 17: add floor-sampled points along each loop segment for slopes and stairs.
			if loopPath and #loopPath >= 2 then
				local dense = { loopPath[1] }
				for index = 1, #loopPath do
					local a = loopPath[index]
					local b = loopPath[index % #loopPath + 1]
					local okSeg, dx, dz, length = pcall(function()
						local dx, dz = b.X - a.X, b.Z - a.Z
						local length = math.sqrt(dx * dx + dz * dz)
						return dx, dz, length
					end)
					if okSeg and finite(length) and length > 0 then
						local steps = math.min(512, math.max(1, math.ceil(length / 4)))
						for s = 1, steps - 1 do
							local t = s / steps
							local sx, sz = a.X + dx * t, a.Z + dz * t
							local sy = floorAt(sx, sz, 20)
							if sy then
								table.insert(dense, Vector3.new(sx, sy + 3.0, sz))
							end
						end
					end
					if index < #loopPath then
						table.insert(dense, b)
					end
				end
				-- Pass 55 target 2: drop a near-zero end segment so the wrap turn cannot stick or hop.
				if #dense >= 2 and (dense[#dense] - dense[1]).Magnitude < 0.5 then
					table.remove(dense)
				end
				if #dense >= 2 then
					loopPath = dense
				end
			end
			if not loopPath or #loopPath < 2 then
				-- Pass 36 round 05: guard the no solid ground loop print inside pcall.
				pcall(function()
					-- Pass 36 round 05: guard the no solid ground loop print inside pcall.
				pcall(function()
					print(string.format("[Folk] %s skipped: no solid ground on loop", cfg.name))
				end)
				end)
				loopPath = nil
			else
				-- Pass 36 round 08: guard the loop summary print inside pcall.
				pcall(function()
					-- Pass 36 round 08: guard the loop summary print inside pcall.
				pcall(function()
					print(string.format("[Folk] loop %s: %s", cfg.name, table.concat(partsText, " -> ")))
				end)
				end)
				-- Pass 30 round 19: guard the floorY floorAt call inside pcall.
				local okFloorY, floorYNow = pcall(floorAt, x, z, 20)
				floorY = if okFloorY then floorYNow else nil
				if not floorY then
					-- Pass 38 round 04: guard the no floor under loop start print inside pcall.
					pcall(function()
						print(string.format("[Folk] %s skipped: no floor under loop start", cfg.name))
					end)
					continue
				end
				-- Pass 37 round 15: guard the walk path clearance check inside pcall.
				local okPathClear, pathClearOk = pcall(function()
					if not pathClear(loopPath, occupied) then
						return false
					end
					return true
				end)
				if not okPathClear or not pathClearOk then
					-- Pass 36 round 06: guard the walk path blocked print inside pcall.
					pcall(function()
						print(string.format("[Folk] %s skipped: walk path blocked", cfg.name))
					end)
					loopPath = nil
				end
			end
			if not loopPath then
				-- Pass 20 round 11: a walker whose loop is missing or blocked still appears, standing on a clear spot.
				-- Pass 37 round 13: guard the blocked-loop fallback findSpot call inside pcall.
				local okFallbackSpot, sx, sz = pcall(function()
					local sx, sz = findSpot(cfg.x, cfg.z, occupied)
					return sx, sz
				end)
				if not okFallbackSpot then
					sx, sz = nil, nil
				end
				if not sx then
					-- Pass 36 round 07: guard the no clear spot print inside pcall.
					pcall(function()
						print(string.format("[Folk] %s skipped: no clear spot", cfg.name))
					end)
					continue
				end
				-- Pass 42 round 14: guard the walker loop spot copy inside pcall.
				pcall(function()
					x, z = sx, sz
				end)
				-- Pass 30 round 19: guard the floorY floorAt call inside pcall.
				local okFloorY, floorYNow = pcall(floorAt, x, z, 20)
				floorY = if okFloorY then floorYNow else nil
				if not floorY then
					-- Pass 38 round 05: guard the no floor print inside pcall.
					pcall(function()
						print(string.format("[Folk] %s skipped: no floor", cfg.name))
					end)
					continue
				end
			end
		else
			-- Pass 45 round 16: a bad findSpot call cannot abort the whole town build.
			local okStationSpot, sx, sz = pcall(function()
				local sx, sz = findSpot(cfg.x, cfg.z, occupied)
				return sx, sz
			end)
			if not okStationSpot then
				sx, sz = nil, nil
			end
			if not sx then
				-- Pass 36 round 07: guard the no clear spot print inside pcall.
				pcall(function()
					print(string.format("[Folk] %s skipped: no clear spot", cfg.name))
				end)
				continue
			end
			x, z = sx, sz
			-- Pass 30 round 19: guard the floorY floorAt call inside pcall.
			local okFloorY, floorYNow = pcall(floorAt, x, z, 20)
			floorY = if okFloorY then floorYNow else nil
			if not floorY then
				-- Pass 38 round 05: guard the no floor print inside pcall.
				pcall(function()
					print(string.format("[Folk] %s skipped: no floor", cfg.name))
				end)
				continue
			end
		end

		-- Pass 24 round 14: guard the People.build call inside pcall.
		local okBuild, model = pcall(function()
			local model = People.build(cfg)
			return model
		end)
		if not okBuild then
			model = nil
		end
		if not model then
			continue
		end
		-- Pass 23 round 19: guard attaching the built person to the TownFolk folder inside pcall.
		local okAttach = pcall(function()
			model.Parent = holder
		end)
		if not okAttach then
			pcall(function()
				model:Destroy()
			end)
			continue
		end
		-- Pass 47 rounds 16/17: align the name tag and talk header on one clean display copy.
		local shownCopy = cleanCopy(cfg)
		pcall(function()
			model:SetAttribute("PersonName", shownCopy)
			local hum = model:FindFirstChildOfClass("Humanoid")
			if hum then
				hum.DisplayName = shownCopy
			end
		end)
		-- Pass 14 round 8: only read a table look target, so a malformed cfg.look is ignored, not an error.
		local safeLook = if type(cfg.look) == "table" then cfg.look else nil
		-- Pass 25 round 16: guard the look target field reads inside pcall.
		local okLook, lookX, lookZ = pcall(function()
			local lookX = safeLook and safeLook.X
			local lookZ = safeLook and safeLook.Z
			return lookX, lookZ
		end)
		if not okLook then
			lookX, lookZ = nil, nil
		end
		if type(lookX) ~= "number" or type(lookZ) ~= "number" or lookX ~= lookX or lookZ ~= lookZ
			or math.abs(lookX) == math.huge or math.abs(lookZ) == math.huge then
			-- Pass 42 round 16: guard the fallback look target copy inside pcall.
			pcall(function()
				lookX, lookZ = x - 1, z
			end)
		end
		-- Pass 12 round 5: a look target on the spot itself would face a zero vector.
		-- Pass 44 round 16: guard the look delta math inside pcall.
		local okLookDelta, lookDX, lookDZ = pcall(function()
			local lookDX, lookDZ = lookX - x, lookZ - z
			return lookDX, lookDZ
		end)
		if not okLookDelta then
			lookDX, lookDZ = 0, 0
		end
		if lookDX ~= lookDX or lookDZ ~= lookDZ or math.abs(lookDX) == math.huge or math.abs(lookDZ) == math.huge
			or (lookDX * lookDX + lookDZ * lookDZ) < 0.000001 then
			lookX, lookZ = x - 1, z
		end
		-- Pass 35 round 07: guard the spot Vector3 creation inside pcall.
		local okSpot, spot = pcall(function()
			local spot = Vector3.new(x, floorY + 3.0, z)
			return spot
		end)
		if not okSpot or not spot then
			continue
		end
		-- Pass 30 round 20: guard the look CFrame call inside pcall.
		local okLook, look = pcall(function()
			local look = CFrame.lookAt(spot, Vector3.new(lookX, floorY + 3.0, lookZ))
			return look
		end)
		if not okLook or not look then
			look = CFrame.new(spot)
		end

		if cfg.role == "sit" then
			-- Pass 24 round 16: guard the People.sit call inside pcall.
			pcall(function()
				People.sit(model, look * CFrame.new(0, -1.2, 0))
			end)
		elseif cfg.loop and loopPath then
			-- Pass 24 round 16: guard the People.walkLoop call inside pcall.
			pcall(function()
				People.walkLoop(model, loopPath, cfg.speed or 4.5)
			end)
			-- Pass 45 round 15: if the loop was refused, stand the walker on a clear spot instead of leaving it at the origin.
			local walking = false
			pcall(function()
				for _, entry in ipairs(People.tracked or {}) do
					if entry.model == model and entry.waypoints then
						walking = true
						break
					end
				end
			end)
			if not walking then
				pcall(function()
					People.stand(model, look)
				end)
			end
		else
			-- Pass 24 round 15: guard the People.stand call inside pcall.
			pcall(function()
				People.stand(model, look)
			end)
		end

		-- Pass 26 round 15: guard the nearest doorway call inside pcall.
		local okDoor, doorName, doorDist = pcall(function()
			local doorName, doorDist = nearestDoorway(spot)
			return doorName, doorDist
		end)
		if not okDoor then
			doorName, doorDist = "none", 1e9
		end
		-- Pass 26 round 14: guard the clearance report call inside pcall.
		local okClear, clear = pcall(function()
			local clear = clearAt(x, floorY, z)
			return clear
		end)
		if not okClear then
			clear = nil
		end
		-- Pass 35 round 05: guard the spot report print inside pcall.
		pcall(function()
			print(string.format("[Folk] %s (%s) at %.0f,%.0f,%.0f clear %s nearest doorway %s %.0f studs rig R6", cfg.name, cfg.role, spot.X, spot.Y, spot.Z, tostring(clear), doorName, doorDist))
		end)
		-- Pass 37 round 14: guard the walker loop condition inside pcall.
		local okLoopOn, isLoopOn = pcall(function()
			if cfg.loop and loopPath then
				return true
			end
			return false
		end)
		if okLoopOn and isLoopOn then
			for _, wp in ipairs(loopPath) do
				table.insert(occupied, { x = wp.X, z = wp.Z })
			end
			-- Pass 37 round 16: guard the loop path sample scan inside pcall.
			local okSamples = pcall(function()
				for _, wp in ipairs(pathSamples(loopPath)) do
					table.insert(occupied, { x = wp.X, z = wp.Z })
				end
			end)
		else
			table.insert(occupied, { x = x, z = z })
		end
		-- Pass 40 round 16: guard the built folk counter increment inside pcall.
		pcall(function()
			built += 1
		end)
		end
	end
end

	local humans = 0
	-- Pass 22 round 18: guard the holder descendant scan inside pcall.
	local okList, list = pcall(function()
		return holder:GetDescendants()
	end)
	if not okList or type(list) ~= "table" then
		list = {}
	end
	for _, d in ipairs(list) do
		-- Pass 17 round 6: guard the Humanoid count IsA check inside pcall.
		local okHuman, isHuman = pcall(function()
			return d:IsA("Humanoid")
		end)
		if okHuman and isHuman then
			-- Pass 41 round 16: guard the human counter increment inside pcall.
			pcall(function()
				humans += 1
			end)
		end
	end
	-- Pass 35 round 06: guard the final summary print inside pcall.
	pcall(function()
		print(string.format("[Folk] %d people built on stock R6, %d Humanoids, %d parts", built, humans, #list))
	end)
end

TownFolk.FOLK = FOLK
return TownFolk
