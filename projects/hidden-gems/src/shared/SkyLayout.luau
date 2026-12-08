--!strict
-- Pure Skyreach plan. The dock, three islands, two bridges and the pines live here so
-- the server builder and the headless spec read the same rectangles. The validator
-- catches the failure that a loose literal set hid in v54: a bridge that reaches neither
-- the dock nor an island, or a tree rooted in empty air.

export type Rect = {
	id: string,
	x: number,
	z: number,
	w: number,
	d: number,
}

export type Island = Rect & {
	top: number,
	-- The high island is intentionally air-only; the Sky Manta is its route.
	airOnly: boolean?,
}

export type Bridge = Rect & {
	top: number,
}

export type Tree = {
	id: string,
	x: number,
	z: number,
	-- Surface height, copied from the island so the builder never guesses.
	top: number,
	island: string,
	size: number,
}

export type Vein = {
	id: string,
	x: number,
	z: number,
	top: number,
}

export type Outpost = {
	id: string,
	x: number,
	z: number,
	top: number,
	w: number,
	d: number,
}


local dock: Island = { id = "SkyDock", x = 0, z = 620, w = 58, d = 58, top = 81 }

local islands: { Island } = {
	{ id = "SkyIslandWest", x = -105, z = 600, w = 44, d = 34, top = 79.2 },
	{ id = "SkyIslandEast", x = 110, z = 660, w = 48, d = 38, top = 83.2 },
	{ id = "SkyIslandHigh", x = -45, z = 690, w = 36, d = 30, top = 87.2, airOnly = true },
}

local bridges: { Bridge } = {
	-- West bridge: z 608..616, a real 8-stud overlap with the island and 25 with the
	-- dock; the old z 620 edge joint had only a one-stud lip.
	{ id = "SkyBridgeWest", x = -55, z = 612, w = 76, d = 8, top = 80 },
	-- East bridge: x 25.5..89.5, over 3 studs onto both the dock and the island.
	{ id = "SkyBridgeEast", x = 57.5, z = 645, w = 64, d = 8, top = 82 },
}

local trees: { Tree } = {
	{ id = "SkyPineWest", x = -105, z = 600, top = 79.2, island = "SkyIslandWest", size = 18 },
	-- The east seam is at (105, 660); this pine's canopy stops short of it.
	{ id = "SkyPineEast", x = 122, z = 660, top = 83.2, island = "SkyIslandEast", size = 18 },
	{ id = "SkyPineHigh", x = -56, z = 696, top = 87.2, island = "SkyIslandHigh", size = 14 },
}

local veins: { Vein } = {
	{ id = "SkySeamEast", x = 105, z = 660, top = 83.2 },
	{ id = "SkySeamWest", x = -90, z = 604, top = 79.2 },
}

local outposts: { Outpost } = {
	-- A real high-island landing/return pad. Its east edge stops one stud short of the
	-- high pine canopy, so a Manta can spawn and be reboarded without clipping the tree.
	{ id = "SkyreachHigh", x = -38, z = 690, top = 87.2, w = 20, d = 22 },
}

local SkyLayout = {}

function SkyLayout.dock(): Island
	return dock
end

function SkyLayout.islands(): { Island }
	return islands
end

function SkyLayout.bridges(): { Bridge }
	return bridges
end

function SkyLayout.trees(): { Tree }
	return trees
end

function SkyLayout.veins(): { Vein }
	return veins
end

function SkyLayout.outposts(): { Outpost }
	return outposts
end

function SkyLayout.mantaCruiseY(): number
	-- A fixed cruise height has to clear the tallest pine, not just the island surface.
	-- The east/high pines reach 101.2, so 103.5 leaves 1.2 at the chassis underside.
	local highest = 0
	for _, island in islands do
		highest = math.max(highest, island.top)
	end
	for _, tree in trees do
		highest = math.max(highest, tree.top + tree.size)
	end
	return highest + 2.3
end

function SkyLayout.island(id: string): Island?
	for _, item in islands do
		if item.id == id then
			return item
		end
	end
	return nil
end

local function overlap(a: Rect, b: Rect): (number, number)
	local x = math.min(a.x + a.w / 2, b.x + b.w / 2) - math.max(a.x - a.w / 2, b.x - b.w / 2)
	local z = math.min(a.z + a.d / 2, b.z + b.d / 2) - math.max(a.z - a.d / 2, b.z - b.d / 2)
	return x, z
end

local function contains(rect: Rect, x: number, z: number): boolean
	return x >= rect.x - rect.w / 2
		and x <= rect.x + rect.w / 2
		and z >= rect.z - rect.d / 2
		and z <= rect.z + rect.d / 2
end

-- Human-readable errors. An empty list means the sky is buildable and walkable.
function SkyLayout.validate(): { string }
	local errors: { string } = {}
	local seen: { [string]: boolean } = {}
	local function unique(id: string): ()
		if seen[id] then
			table.insert(errors, "duplicate sky id " .. id)
		end
		seen[id] = true
	end

	unique(dock.id)
	if dock.w <= 0 or dock.d <= 0 or dock.top <= 0 then
		table.insert(errors, "sky dock has invalid dimensions")
	end
	for _, island in islands do
		unique(island.id)
		if island.w <= 0 or island.d <= 0 or island.top <= 0 then
			table.insert(errors, island.id .. " has invalid dimensions")
		end
	end
	for _, bridge in bridges do
		unique(bridge.id)
		if bridge.w <= 0 or bridge.d <= 0 or bridge.top <= 0 then
			table.insert(errors, bridge.id .. " has invalid dimensions")
		end
		local dockX, dockZ = overlap(bridge, dock)
		if dockX < 3 or dockZ < 3 then
			table.insert(errors, bridge.id .. " has less than 3 studs of dock overlap")
		end
		local reachesIsland = false
		for _, island in islands do
			local islandX, islandZ = overlap(bridge, island)
			if islandX >= 3 and islandZ >= 3 then
				reachesIsland = true
				break
			end
		end
		if not reachesIsland then
			table.insert(errors, bridge.id .. " has less than 3 studs of island overlap")
		end
	end

	-- Every island that is not explicitly air-only needs at least one bridge.
	for _, island in islands do
		if not island.airOnly then
			local linked = false
			for _, bridge in bridges do
				local linkX, linkZ = overlap(bridge, island)
				if linkX >= 3 and linkZ >= 3 then
					linked = true
					break
				end
			end
			if not linked then
				table.insert(errors, island.id .. " has no bridge and is not air-only")
			end
		end
	end

	for _, tree in trees do
		unique(tree.id)
		local island = SkyLayout.island(tree.island)
		if not island then
			table.insert(errors, tree.id .. " names an unknown island")
		elseif not contains(island, tree.x, tree.z) then
			table.insert(errors, tree.id .. " is rooted outside " .. island.id)
		elseif math.abs(tree.top - island.top) > 0.01 then
			table.insert(errors, tree.id .. " surface does not match " .. island.id)
		elseif tree.x - tree.size / 2 < island.x - island.w / 2
			or tree.x + tree.size / 2 > island.x + island.w / 2
			or tree.z - tree.size / 2 < island.z - island.d / 2
			or tree.z + tree.size / 2 > island.z + island.d / 2
		then
			table.insert(errors, tree.id .. " canopy overhangs " .. island.id)
		end
		if tree.size <= 0 then
			table.insert(errors, tree.id .. " needs a positive size")
		end
	end

	-- A vein must sit on the island surface, not float over the void. Pines are thick;
	-- keep their canopy/trunk radius plus six studs away from the seam so the mining line
	-- and the glow are both readable.
	for _, vein in veins do
		unique(vein.id)
		local surface = nil
		for _, island in islands do
			if contains(island, vein.x, vein.z) and math.abs(vein.top - island.top) < 0.01 then
				surface = island
				break
			end
		end
		if not surface then
			table.insert(errors, vein.id .. " is not on an island surface")
		end
		for _, tree in trees do
			local dx = tree.x - vein.x
			local dz = tree.z - vein.z
			local radius = tree.size / 2 + 6
			if dx * dx + dz * dz < radius * radius then
				table.insert(errors, vein.id .. " is inside the canopy of " .. tree.id)
			end
		end
	end

	for _, outpost in outposts do
		unique(outpost.id)
		local home = SkyLayout.island("SkyIslandHigh")
		if not home then
			table.insert(errors, outpost.id .. " has no high island")
		elseif not contains(home, outpost.x, outpost.z) then
			table.insert(errors, outpost.id .. " is outside SkyIslandHigh")
		elseif math.abs(outpost.top - home.top) > 0.01 then
			table.insert(errors, outpost.id .. " surface does not match SkyIslandHigh")
		end
		if outpost.w <= 0 or outpost.d <= 0 then
			table.insert(errors, outpost.id .. " has invalid dimensions")
		end
		for _, tree in trees do
			local dx = tree.x - outpost.x
			local dz = tree.z - outpost.z
			local radius = tree.size / 2 + math.max(outpost.w, outpost.d) / 2
			if dx * dx + dz * dz < radius * radius then
				table.insert(errors, outpost.id .. " overlaps " .. tree.id)
			end
		end
	end

	local highest = 0
	for _, island in islands do
		highest = math.max(highest, island.top)
	end
	for _, tree in trees do
		highest = math.max(highest, tree.top + tree.size)
	end
	if SkyLayout.mantaCruiseY() - 1.1 <= highest + 0.5 then
		table.insert(errors, "Sky Manta does not clear the tallest sky pine")
	end
	return errors
end

return SkyLayout
