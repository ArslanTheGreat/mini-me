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

local dock: Island = { id = "SkyDock", x = 0, z = 620, w = 58, d = 58, top = 81 }

local islands: { Island } = {
	{ id = "SkyIslandWest", x = -105, z = 600, w = 44, d = 34, top = 79.2 },
	{ id = "SkyIslandEast", x = 110, z = 660, w = 48, d = 38, top = 83.2 },
	{ id = "SkyIslandHigh", x = -45, z = 690, w = 36, d = 30, top = 87.2, airOnly = true },
}

local bridges: { Bridge } = {
	-- West bridge: dock x -29..29 to island x -127..-83. It overlaps each by 10+ studs.
	{ id = "SkyBridgeWest", x = -55, z = 620, w = 76, d = 8, top = 80 },
	-- East bridge: dock x -29..29 to island x 86..134, with a clean 1.5-stud step up.
	{ id = "SkyBridgeEast", x = 57.5, z = 645, w = 57, d = 8, top = 82 },
}

local trees: { Tree } = {
	{ id = "SkyPineWest", x = -105, z = 600, top = 79.2, island = "SkyIslandWest", size = 18 },
	{ id = "SkyPineEast", x = 110, z = 660, top = 83.2, island = "SkyIslandEast", size = 18 },
	-- Keep the high pine clear of the high-island vehicle pad at (-45, 690).
	{ id = "SkyPineHigh", x = -58, z = 700, top = 87.2, island = "SkyIslandHigh", size = 14 },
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

local function touches(a: Rect, b: Rect): boolean
	local x, z = overlap(a, b)
	return x >= -0.01 and z >= -0.01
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
		if not touches(bridge, dock) then
			table.insert(errors, bridge.id .. " does not reach the sky dock")
		end
		local reachesIsland = false
		for _, island in islands do
			if touches(bridge, island) then
				reachesIsland = true
				break
			end
		end
		if not reachesIsland then
			table.insert(errors, bridge.id .. " does not reach an island")
		end
	end

	-- Every island that is not explicitly air-only needs at least one bridge.
	for _, island in islands do
		if not island.airOnly then
			local linked = false
			for _, bridge in bridges do
				if touches(bridge, island) then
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
		end
		if tree.size <= 0 then
			table.insert(errors, tree.id .. " needs a positive size")
		end
	end
	return errors
end

return SkyLayout
