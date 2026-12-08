--!strict
-- Pure layout data for the Verdant Wilds. Keeping trail rectangles and solid mesas
-- together lets the headless spec prove that every branch joins the network and no
-- rock overlaps a walkable corridor before the server builds a single part.

export type Rect = {
	id: string,
	x: number,
	z: number,
	w: number,
	d: number,
}

export type Mesa = Rect & {
	h: number,
}

export type Water = {
	minX: number,
	maxX: number,
	minZ: number,
	maxZ: number,
	surface: number,
}

-- Shared with the vehicle parking logic; the server Terrain fill and boardwalk use these
-- same wall coordinates.
local WATER: Water = { minX = 260, maxX = 430, minZ = 540, maxZ = 680, surface = 0.15 }

local trails: { Rect } = {
	-- Main north-south trail. Consecutive segments touch edge to edge.
	{ id = "MainTrail_01", x = 0, z = 60, w = 12, d = 14 },
	{ id = "MainTrail_02", x = 0, z = 74, w = 12, d = 14 },
	{ id = "MainTrail_03", x = 0, z = 88, w = 12, d = 14 },
	{ id = "MainTrail_04", x = 0, z = 102, w = 12, d = 14 },
	{ id = "MainTrail_05", x = 0, z = 116, w = 12, d = 14 },
	{ id = "MainTrail_06", x = 0, z = 130, w = 12, d = 14 },
	{ id = "MainTrail_07", x = 0, z = 144, w = 12, d = 14 },
	{ id = "MainTrail_08", x = 0, z = 158, w = 12, d = 14 },
	{ id = "MainTrail_09", x = 0, z = 172, w = 12, d = 14 },
	{ id = "MainTrail_10", x = 0, z = 186, w = 12, d = 14 },
	{ id = "MainTrail_11", x = 0, z = 200, w = 12, d = 14 },
	{ id = "MainTrail_12", x = 0, z = 214, w = 12, d = 14 },
	{ id = "MainTrail_13", x = 0, z = 228, w = 12, d = 14 },
	{ id = "MainTrail_14", x = 0, z = 242, w = 12, d = 14 },
	{ id = "MainTrail_15", x = 0, z = 256, w = 12, d = 14 },
	{ id = "MainTrail_16", x = 0, z = 270, w = 12, d = 14 },
	{ id = "MainTrail_17", x = 0, z = 284, w = 12, d = 14 },
	{ id = "MainTrail_18", x = 0, z = 298, w = 12, d = 14 },
	{ id = "MainTrail_19", x = 0, z = 312, w = 12, d = 14 },
	{ id = "MainTrail_20", x = 0, z = 326, w = 12, d = 14 },

	-- West branch into the pines, with a return loop instead of a dead end.
	{ id = "PineBranch_01", x = -24, z = 128, w = 48, d = 9 },
	{ id = "PineBranch_02", x = -77, z = 128, w = 62, d = 9 },
	{ id = "PineBranch_03", x = -108, z = 148, w = 9, d = 42 },
	{ id = "PineBranch_03b", x = -108, z = 178, w = 9, d = 22 },
	{ id = "PineBranch_04", x = -108, z = 190, w = 44, d = 9 },
	{ id = "PineReturnWest", x = -55, z = 190, w = 70, d = 9 },
	{ id = "PineReturnEast", x = -9, z = 190, w = 22, d = 9 },

	-- East branch to the lake. The last joint stops one stud short of the dock.
	{ id = "LakeBranch_01", x = 30, z = 128, w = 54, d = 9 },
	{ id = "LakeBranch_01b", x = 65, z = 128, w = 20, d = 9 },
	{ id = "LakeBranch_02", x = 78, z = 138, w = 9, d = 26 },
	{ id = "LakeBranch_03", x = 72, z = 154, w = 30, d = 9 },

	-- North branch across the canyon floor to Frost Ridge.
	{ id = "FrostBranch_01", x = -24, z = 272, w = 48, d = 9 },
	{ id = "FrostBranch_01b", x = -61, z = 278, w = 30, d = 9 },
	{ id = "FrostBranch_02", x = -72, z = 284, w = 9, d = 42 },
	{ id = "FrostBranch_03", x = -96, z = 306, w = 54, d = 9 },
}

-- The frontier continues the same trail north instead of ending at Frost Ridge. Each
-- 28-stud segment overlaps its predecessor by two studs, so a player can walk from the
-- quarry to the far north without a teleport. The new branches are appended after the
-- original network to keep the connectivity proof simple.
for index = 1, 11 do
	table.insert(trails, {
		id = string.format("FrontierTrail_%02d", index),
		x = 0,
		z = 340 + (index - 1) * 28,
		w = 14,
		d = 28,
	})
end

-- Mossback Highlands is a western land loop; Glasswater Deeps is reached by an eastern
-- boardwalk spur. Both touch the main frontier trail rather than ending in mid-air.
table.insert(trails, { id = "MossbackBranch_01", x = -90, z = 564, w = 180, d = 10 })
table.insert(trails, { id = "MossbackBranch_02", x = -240, z = 568, w = 120, d = 16 })
table.insert(trails, { id = "MossbackLoop", x = -295, z = 600, w = 10, d = 60 })
table.insert(trails, { id = "GlasswaterBranch_01", x = 130, z = 592, w = 270, d = 10 })
table.insert(trails, { id = "GlasswaterDock", x = 250, z = 604, w = 34, d = 24 })

local mesas: { Mesa } = {
	{ id = "Mesa_01", x = -80, z = 230, w = 22, d = 18, h = 24 },
	{ id = "Mesa_02", x = 55, z = 255, w = 18, d = 22, h = 18 },
	{ id = "Mesa_03", x = 78, z = 238, w = 24, d = 20, h = 28 },
	{ id = "Mesa_04", x = 88, z = 286, w = 20, d = 18, h = 20 },
	{ id = "Mesa_05", x = -30, z = 316, w = 28, d = 18, h = 34 },
	{ id = "Mesa_06", x = 34, z = 314, w = 26, d = 20, h = 30 },
	{ id = "Mesa_07", x = -30, z = 290, w = 16, d = 16, h = 14 },
	{ id = "Mesa_08", x = 100, z = 310, w = 18, d = 18, h = 16 },
	{ id = "Mesa_09", x = -200, z = 480, w = 24, d = 20, h = 26 },
	{ id = "Mesa_10", x = 190, z = 500, w = 22, d = 24, h = 22 },
	{ id = "Mesa_11", x = -350, z = 650, w = 24, d = 20, h = 28 },
	{ id = "Mesa_12", x = 180, z = 660, w = 26, d = 20, h = 24 },
	{ id = "Mesa_13", x = -120, z = 430, w = 18, d = 18, h = 18 },
	{ id = "Mesa_14", x = 120, z = 430, w = 18, d = 18, h = 16 },
}

local WildsLayout = {}

local function signed_overlap(a: Rect, b: Rect): (number, number)
	local x = math.min(a.x + a.w / 2, b.x + b.w / 2) - math.max(a.x - a.w / 2, b.x - b.w / 2)
	local z = math.min(a.z + a.d / 2, b.z + b.d / 2) - math.max(a.z - a.d / 2, b.z - b.d / 2)
	return x, z
end

local function touches(a: Rect, b: Rect): boolean
	local x, z = signed_overlap(a, b)
	return x >= -0.01 and z >= -0.01
end

local function overlap_area(a: Rect, b: Rect): number
	local x, z = signed_overlap(a, b)
	return math.max(0, x) * math.max(0, z)
end

function WildsLayout.trails(): { Rect }
	return trails
end

function WildsLayout.mesas(): { Mesa }
	return mesas
end

-- Returns human-readable errors. An empty list means every branch joins an existing
-- walkable segment and no mesa footprint cuts through a trail.
function WildsLayout.water(): Water
	return WATER
end

function WildsLayout.validate(): { string }
	local errors: { string } = {}
	local seen: { [string]: boolean } = {}
	for index, trail in trails do
		if seen[trail.id] then
			table.insert(errors, "duplicate trail id " .. trail.id)
		end
		seen[trail.id] = true
		if index > 1 then
			local joined = false
			for earlier = 1, index - 1 do
				if touches(trail, trails[earlier]) then
					joined = true
					break
				end
			end
			if not joined then
				table.insert(errors, trail.id .. " is disconnected")
			end
		end
		for _, mesa in mesas do
			if overlap_area(trail, mesa) > 0.1 then
				table.insert(errors, string.format("%s overlaps %s", trail.id, mesa.id))
			end
		end
	end
	return errors
end

return WildsLayout
