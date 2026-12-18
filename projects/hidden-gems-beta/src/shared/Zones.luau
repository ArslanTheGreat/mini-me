--!strict
-- ReplicatedStorage/Shared/Zones
-- Which volume a player is inside: surface, mine or cavern. This replaces the old global test
-- `HumanoidRootPart.Position.Y < DayCycle.MOUTH_Y`, which made one player in the pit darken the sky for
-- everybody. A point is inside a zone when it is inside that zone's VOLUME, not when it is below a height.
--
-- The volumes come from the built world. A caller that has the place in hand passes the boxes it measured
-- from the real parts (see `Zones.boundsFromModel` in the client); a caller without them gets the built-in
-- numbers below, which match the mine mouth (-6) and the cavern tiers (-33 / -75 / -117).
--
-- Plain tables, no Roblox globals, so a headless Luau run can test this file.

local Zones = {}

Zones.MOUTH_Y = -6 -- the mine mouth: the top of the mine volume
Zones.CAVERN_Y = -30 -- below this the cavern tiers own the volume (tier 1 floor is -33)
Zones.FOOTPRINT = 320 -- half-width of the workings, in studs, around the shaft

-- One volume per zone. `min`/`max` are inclusive on min and exclusive on max, like a Luau range.
Zones.volumes = {
	cavern = {
		name = "cavern",
		min = { x = -Zones.FOOTPRINT, y = -400, z = -Zones.FOOTPRINT },
		max = { x = Zones.FOOTPRINT, y = Zones.CAVERN_Y, z = Zones.FOOTPRINT },
	},
	mine = {
		name = "mine",
		min = { x = -Zones.FOOTPRINT, y = Zones.CAVERN_Y, z = -Zones.FOOTPRINT },
		max = { x = Zones.FOOTPRINT, y = Zones.MOUTH_Y, z = Zones.FOOTPRINT },
	},
	surface = {
		name = "surface",
		min = { x = -math.huge, y = Zones.MOUTH_Y, z = -math.huge },
		max = { x = math.huge, y = math.huge, z = math.huge },
	},
}

local ORDER = { "cavern", "mine", "surface" }

function Zones.contains(volume, point): boolean
	if type(volume) ~= "table" or type(point) ~= "table" then
		return false
	end
	local p = point :: any
	local lo = volume.min
	local hi = volume.max
	if type(lo) ~= "table" or type(hi) ~= "table" then
		return false
	end
	if type(p.x) ~= "number" or type(p.y) ~= "number" or type(p.z) ~= "number" then
		return false
	end
	if type(lo.x) ~= "number" or type(lo.y) ~= "number" or type(lo.z) ~= "number" then
		return false
	end
	if type(hi.x) ~= "number" or type(hi.y) ~= "number" or type(hi.z) ~= "number" then
		return false
	end
	return p.x >= lo.x and p.x < hi.x
		and p.y >= lo.y and p.y < hi.y
		and p.z >= lo.z and p.z < hi.z
end

-- The volume a point sits in. `volumes` lets a caller pass measured boxes; the defaults are used otherwise.
function Zones.of(point, volumes): string
	local set = if type(volumes) == "table" then volumes else Zones.volumes
	if type(set) ~= "table" then
		set = Zones.volumes
	end
	for _, key in ipairs(ORDER) do
		local volume = if type(set) == "table" then set[key] else nil
		if volume and Zones.contains(volume, point) then
			return key
		end
	end
	return "surface"
end

function Zones.isDark(zone: string?): boolean
	return zone == "mine" or zone == "cavern"
end

-- A box from a model's world bounds, in the shape Zones.of expects. Kept separate so the client can measure
-- the real workings instead of trusting a constant.
function Zones.box(minX: number, minY: number, minZ: number, maxX: number, maxY: number, maxZ: number)
	if type(minX) ~= "number" or type(minY) ~= "number" or type(minZ) ~= "number" or type(maxX) ~= "number" or type(maxY) ~= "number" or type(maxZ) ~= "number"
		or minX ~= minX or minY ~= minY or minZ ~= minZ or maxX ~= maxX or maxY ~= maxY or maxZ ~= maxZ
		or math.abs(minX) == math.huge or math.abs(minY) == math.huge or math.abs(minZ) == math.huge
		or math.abs(maxX) == math.huge or math.abs(maxY) == math.huge or math.abs(maxZ) == math.huge then
		return { min = { x = 0, y = 0, z = 0 }, max = { x = 0, y = 0, z = 0 } }
	end
	return {
		min = { x = minX, y = minY, z = minZ },
		max = { x = maxX, y = maxY, z = maxZ },
	}
end

return Zones
