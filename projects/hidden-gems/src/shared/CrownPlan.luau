--!strict
-- Pure plan for Crown Isle, the floating terraced crater west of Skyreach.
--
-- The island is one circle with four grass terraces that step down into a cloud
-- crater. A long bridge joins the east rim to Skyreach; a processional ramp cuts
-- through the terraces to the crater lip, then a cloud bridge reaches the Endless
-- Descent headframe in the centre. The data is pure so the server builder and the
-- headless spec share one set of radii, heights and seam spots.

export type Vec = { x: number, y: number, z: number }

export type Terrace = {
	id: string,
	name: string,
	-- Walkable ring: the inner edge is nearer the crater.
	inner: number,
	outer: number,
	top: number,
}

export type VeinSpot = {
	id: string,
	angle: number,
	radius: number,
	top: number,
}

export type Bridge = {
	z: number,
	width: number,
	top: number,
	-- East end on Skyreach, west end on the Crown rim.
	startX: number,
	endX: number,
}

local CENTER: Vec = { x = -1150, y = 330, z = 0 }
local RADIUS = 340
local CRATER_RADIUS = 130
local CRATER_FLOOR = 296
local PROCESS_ANGLE = 0 -- east; the bridge and the way down share one sightline

-- Rings overlap by four studs so no seam opens between two levels. The outer ring
-- is the market lawn; each lower ring is a tree terrace; the lip is stone.
local TERRACES: { Terrace } = {
	{ id = "crown", name = "Crown Lawn", inner = 248, outer = RADIUS, top = 330 },
	{ id = "upper", name = "Upper Green", inner = 202, outer = 252, top = 322 },
	{ id = "middle", name = "Middle Green", inner = 162, outer = 206, top = 314 },
	{ id = "lip", name = "Crater Lip", inner = 128, outer = 166, top = 306 },
}

local BRIDGE: Bridge = { z = 0, width = 18, top = 330, startX = -430, endX = -810 }

-- A paved market shelf on the west side. It covers the terraces under it, like the
-- stone apron in the reference image.
local PLAZA = { x = CENTER.x - 245, z = CENTER.z, y = 330, w = 200, d = 132 }

-- Eight seams, all on a terrace top, clear of the processional line and the market.
local VEINS: { VeinSpot } = {
	{ id = "crown_seam_dawn", angle = 25, radius = 300, top = 330 },
	{ id = "crown_seam_dusk", angle = 335, radius = 300, top = 330 },
	{ id = "crown_seam_market", angle = 215, radius = 300, top = 330 },
	{ id = "crown_seam_north", angle = 100, radius = 225, top = 322 },
	{ id = "crown_seam_south", angle = 260, radius = 225, top = 322 },
	{ id = "crown_seam_west", angle = 135, radius = 185, top = 314 },
	{ id = "crown_seam_east", angle = 20, radius = 185, top = 314 },
	{ id = "crown_seam_rain", angle = 300, radius = 185, top = 314 },
}

local ARRIVAL: Vec = { x = -415, y = 332, z = 0 }
local GATE: Vec = { x = -798, y = 330, z = 0 }
local QUARRY_PORTAL: Vec = { x = -62, y = 0, z = 48 }

local CrownPlan = {}

function CrownPlan.center(): Vec
	return { x = CENTER.x, y = CENTER.y, z = CENTER.z }
end

function CrownPlan.radius(): number
	return RADIUS
end

function CrownPlan.crater_radius(): number
	return CRATER_RADIUS
end

function CrownPlan.crater_floor(): number
	return CRATER_FLOOR
end

function CrownPlan.terraces(): { Terrace }
	return TERRACES
end

function CrownPlan.mouth(): Vec
	return { x = CENTER.x, y = CRATER_FLOOR, z = CENTER.z }
end

function CrownPlan.bridge(): Bridge
	return BRIDGE
end

function CrownPlan.plaza(): { x: number, z: number, y: number, w: number, d: number }
	return PLAZA
end

function CrownPlan.veins(): { VeinSpot }
	return VEINS
end

function CrownPlan.vein_position(spot: VeinSpot): Vec
	local angle = math.rad(spot.angle)
	return {
		x = CENTER.x + math.cos(angle) * spot.radius,
		y = spot.top,
		z = CENTER.z + math.sin(angle) * spot.radius,
	}
end

function CrownPlan.arrival(): Vec
	return ARRIVAL
end

function CrownPlan.gate(): Vec
	return GATE
end

function CrownPlan.quarry_portal(): Vec
	return QUARRY_PORTAL
end

function CrownPlan.process_angle(): number
	return PROCESS_ANGLE
end

-- A point on the processional line, used by the builder for ramps and rails and by
-- the validator to keep seams off the walkway.
function CrownPlan.process_point(radius: number, top: number): Vec
	return {
		x = CENTER.x + math.cos(math.rad(PROCESS_ANGLE)) * radius,
		y = top,
		z = CENTER.z + math.sin(math.rad(PROCESS_ANGLE)) * radius,
	}
end

local function terrace_for_radius(radius: number, top: number): Terrace?
	for _, terrace in TERRACES do
		if radius >= terrace.inner and radius <= terrace.outer and math.abs(terrace.top - top) < 0.01 then
			return terrace
		end
	end
	return nil
end

local function inside_plaza(x: number, z: number, margin: number): boolean
	return x >= PLAZA.x - PLAZA.w / 2 - margin
		and x <= PLAZA.x + PLAZA.w / 2 + margin
		and z >= PLAZA.z - PLAZA.d / 2 - margin
		and z <= PLAZA.z + PLAZA.d / 2 + margin
end

function CrownPlan.validate(): { string }
	local problems: { string } = {}
	if RADIUS <= CRATER_RADIUS + 100 then
		table.insert(problems, "the crown needs a wide walkable rim")
	end
	if CRATER_FLOOR >= TERRACES[#TERRACES].top then
		table.insert(problems, "the crater is not below the lip")
	end
	local previous = math.huge
	for _, terrace in TERRACES do
		if terrace.inner >= terrace.outer then
			table.insert(problems, terrace.id .. " has an inverted ring")
		end
		if terrace.outer > RADIUS + 0.01 then
			table.insert(problems, terrace.id .. " leaves the crown")
		end
		if terrace.top >= previous then
			table.insert(problems, terrace.id .. " does not step down toward the crater")
		end
		previous = terrace.top
	end
	if BRIDGE.endX >= BRIDGE.startX then
		table.insert(problems, "the bridge does not run from Skyreach to the crown")
	end
	if math.abs(BRIDGE.startX - (-430)) > 1 then
		table.insert(problems, "the bridge start is not on the Skyreach rim")
	end
	if math.abs(BRIDGE.endX - (CENTER.x + RADIUS)) > 1 then
		table.insert(problems, "the bridge end is not on the crown rim")
	end
	if BRIDGE.width < 12 then
		table.insert(problems, "the bridge is too narrow for a party")
	end
	if BRIDGE.top ~= TERRACES[1].top then
		table.insert(problems, "the bridge does not meet the crown lawn")
	end
	local mouth = CrownPlan.mouth()
	if math.abs(mouth.x - CENTER.x) > 0.01 or math.abs(mouth.z - CENTER.z) > 0.01 then
		table.insert(problems, "the descent mouth is not in the crater centre")
	end
	if mouth.y ~= CRATER_FLOOR then
		table.insert(problems, "the descent mouth is not on the crater floor")
	end
	local seen: { [string]: boolean } = {}
	for _, spot in VEINS do
		if seen[spot.id] then
			table.insert(problems, "duplicate seam id " .. spot.id)
		end
		seen[spot.id] = true
		local at = CrownPlan.vein_position(spot)
		if spot.radius <= CRATER_RADIUS or spot.radius >= RADIUS then
			table.insert(problems, spot.id .. " is not on a walkable terrace")
		end
		if not terrace_for_radius(spot.radius, spot.top) then
			table.insert(problems, spot.id .. " has no terrace under it")
		end
		if inside_plaza(at.x, at.z, 12) then
			table.insert(problems, spot.id .. " is inside the market")
		end
		local dx = at.x - CENTER.x
		local dz = at.z - CENTER.z
		local walkX = math.cos(math.rad(PROCESS_ANGLE))
		local walkZ = math.sin(math.rad(PROCESS_ANGLE))
		local offLine = math.abs(dx * walkZ - dz * walkX)
		if offLine < 14 then
			table.insert(problems, spot.id .. " blocks the processional way")
		end
	end
	if #VEINS < 6 then
		table.insert(problems, "the crown needs at least six seams")
	end
	if inside_plaza(ARRIVAL.x, ARRIVAL.z, 0) then
		table.insert(problems, "the arrival point is inside the market")
	end
	return problems
end

return CrownPlan
