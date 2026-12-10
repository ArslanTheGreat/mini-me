--!strict
-- Pure vehicle blueprints. Physics is built by the server with constraints; these
-- numbers are the single source for speed, clearance, seat count and garage unlock.

local Layout = require("./ArchipelagoLayout")
local AirControl = require("./AirControl")

export type Mode = "land" | "hover" | "sub" | "air" | "water"

export type Bounds = {
	minX: number,
	maxX: number,
	minZ: number,
	maxZ: number,
}

export type VehicleSpec = {
	id: string,
	name: string,
	role: string,
	unlockLevel: number,
	seats: number,
	maxSpeed: number,
	reverseSpeed: number,
	turnSpeed: number,
	clearance: number,
	height: number,
	hover: boolean,
	mode: Mode,
	-- Air and sub machines hold a cruising altitude/depth; land machines ignore these.
	cruiseY: number?,
	depth: number?,
	accent: { number },
	description: string,
}

local VEHICLES: { VehicleSpec } = {
	{
		id = "buggy",
		name = "Dune Buggy",
		role = "Surface scout",
		unlockLevel = 1,
		seats = 2,
		maxSpeed = 54,
		reverseSpeed = 22,
		turnSpeed = 2.4,
		clearance = 2.6,
		height = 4.4,
		hover = false,
		mode = "land",
		accent = { 255, 190, 92 },
		description = "Four sprung wheels, a high chassis and enough torque for the wilds.",
	},
	{
		id = "skiff",
		name = "Harbour Skiff",
		role = "Water transport",
		unlockLevel = 4,
		seats = 2,
		maxSpeed = 46,
		reverseSpeed = 16,
		turnSpeed = 2.1,
		clearance = 1.6,
		height = 2.2,
		hover = false,
		mode = "water",
		accent = { 96, 238, 224 },
		description = "A small powered boat. It floats, it turns, and it stays on the water.",
	},
	{
		id = "rig",
		name = "Core Rig",
		role = "Heavy breaker",
		unlockLevel = 7,
		seats = 1,
		maxSpeed = 20,
		reverseSpeed = 10,
		turnSpeed = 1.1,
		clearance = 3.2,
		height = 7.2,
		hover = false,
		mode = "land",
		accent = { 255, 112, 78 },
		description = "Armored, slow and built to grind through brittle core barriers.",
	},
	{
		id = "sub",
		name = "Glasswing Sub",
		role = "Reef runner",
		unlockLevel = 5,
		seats = 2,
		maxSpeed = 30,
		reverseSpeed = 14,
		turnSpeed = 1.8,
		clearance = 2.4,
		height = 3.6,
		hover = false,
		mode = "sub",
		depth = -14,
		accent = { 116, 244, 224 },
		description = "A glass-hulled diver that holds the reef lane below the surface.",
	},
	{
		id = "ferry",
		name = "Tideferry",
		role = "Island crossing",
		unlockLevel = 1,
		seats = 4,
		maxSpeed = 50,
		reverseSpeed = 20,
		turnSpeed = 1.7,
		clearance = 0.5,
		height = 4.2,
		hover = false,
		mode = "water",
		accent = { 92, 220, 255 },
		description = "A level-one pontoon ferry that carries four across the Glasswater channels.",
	},
	{
		id = "bathysphere",
		name = "Abyssal Bathysphere",
		role = "Deep pressure sphere",
		unlockLevel = 8,
		seats = 2,
		maxSpeed = 18,
		reverseSpeed = 10,
		turnSpeed = 1.2,
		clearance = 2.0,
		height = 5.0,
		hover = false,
		mode = "sub",
		-- The sphere is rated for the Sunken Ruins shelf. It is intentionally slower
		-- than the Glasswing reef runner, but its depth is the gate to the lower ocean.
		depth = -420,
		accent = { 218, 188, 118 },
		description = "A brass pressure sphere with a forward search lamp for the deep shelf.",
	},
	{
		id = "sky",
		name = "Sky Manta",
		role = "Sky ferry",
		unlockLevel = 6,
		seats = 2,
		maxSpeed = 62,
		reverseSpeed = 20,
		turnSpeed = 2.2,
		clearance = 1.8,
		height = 3.2,
		hover = true,
		mode = "air",
		-- The Manta holds a high cruising lane above every Skyreach pine, then the
		-- driver can climb or dive with Space/Shift. Holding Shift settles just above
		-- the sky dock at Y 330; the island itself remains below the flight lane.
		cruiseY = Layout.sky().top + AirControl.cruiseOffset,
		accent = { 255, 214, 120 },
		description = "A wide golden wing that crosses the floating islands above the frontier.",
	},
}

local BY_ID: { [string]: VehicleSpec } = {}
for _, spec in VEHICLES do
	BY_ID[spec.id] = spec
end

-- The drive loop keeps every chassis inside the authored ocean. The old 30-stud land
-- guard cannot stop an air machine or a ferry, so all six share the water boundary.
local WATER = Layout.water()
local BOUNDS: Bounds = {
	minX = WATER.minX + 30,
	maxX = WATER.maxX - 30,
	minZ = WATER.minZ + 30,
	maxZ = WATER.maxZ - 30,
}

local Vehicles = {}

function Vehicles.bounds(): Bounds
	return BOUNDS
end

function Vehicles.list(): { VehicleSpec }
	return VEHICLES
end

function Vehicles.by_id(id: string): VehicleSpec?
	return BY_ID[id]
end

function Vehicles.require(id: string): VehicleSpec
	return assert(BY_ID[id], string.format("unknown vehicle %q", id))
end

function Vehicles.unlocked(level: number): { VehicleSpec }
	local value = math.max(1, math.floor(level))
	local result: { VehicleSpec } = {}
	for _, spec in VEHICLES do
		if value >= spec.unlockLevel then
			table.insert(result, spec)
		end
	end
	return result
end

function Vehicles.can_spawn(id: string, level: number): (boolean, string)
	local spec = Vehicles.by_id(id)
	if not spec then
		return false, "That garage bay is not commissioned"
	end
	if level < spec.unlockLevel then
		return false, string.format("%s unlocks at pickaxe Lv %d", spec.name, spec.unlockLevel)
	end
	return true, ""
end

-- The server maps VehicleSeat throttle/steer into an arcade force. Keep the input
-- conversion in one place so PC, gamepad and thumbstick share a single response curve.
function Vehicles.drive_command(throttle: number, steer: number): (number, number)
	local throttleValue = math.clamp(throttle, -1, 1)
	local steerValue = math.clamp(steer, -1, 1)
	-- Small deadzone keeps a resting thumbstick from drifting a parked rig.
	if math.abs(throttleValue) < 0.04 then
		throttleValue = 0
	end
	if math.abs(steerValue) < 0.06 then
		steerValue = 0
	end
	return throttleValue, steerValue
end

function Vehicles.validate(): { string }
	local problems: { string } = {}
	local seen: { [string]: boolean } = {}
	for _, spec in VEHICLES do
		if seen[spec.id] then
			table.insert(problems, "duplicate vehicle id " .. spec.id)
		end
		seen[spec.id] = true
		if spec.maxSpeed <= 0 or spec.reverseSpeed <= 0 then
			table.insert(problems, spec.id .. " has no drive speed")
		end
		if spec.seats < 1 then
			table.insert(problems, spec.id .. " has no seat")
		end
		if spec.clearance <= 0 or spec.height <= 0 then
			table.insert(problems, spec.id .. " has invalid dimensions")
		end
		if spec.unlockLevel < 1 then
			table.insert(problems, spec.id .. " has an invalid unlock level")
		end
		if spec.mode ~= "land" and spec.mode ~= "hover" and spec.mode ~= "sub" and spec.mode ~= "air" and spec.mode ~= "water" then
			table.insert(problems, spec.id .. " has an unknown travel mode")
		end
		if spec.mode == "water" and not spec.hover and spec.seats < 2 then
			table.insert(problems, spec.id .. " is a ferry without passenger seats")
		end
		if spec.mode == "air" and (spec.cruiseY == nil or spec.cruiseY <= 0) then
			table.insert(problems, spec.id .. " has no air cruise height")
		end
		if spec.mode == "sub" and (spec.depth == nil or spec.depth >= 0) then
			table.insert(problems, spec.id .. " has no underwater depth")
		end
	end
	return problems
end

return Vehicles
