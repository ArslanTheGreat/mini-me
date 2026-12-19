--!nonstrict
-- ServerScriptService/BetaServer/RouteScan
-- Pass 92: a 4 stud grid over the main route. Every cell is raycast down from above its floor. A cell with no
-- ground near the floor is a gap, and it is filled with a slate slab. Two numbers out: found and filled.

local RouteScan = {}
math.randomseed(7)

local GRID = 4
local TOLERANCE = 10

local REGIONS = {
	{ "village spawn", 3960, 4032, 786, 842, 4, 6 },
	{ "plaza", 3980, 4090, 700, 790, 4, 6 },
	{ "ramp, plaza to timber", 4090, 4320, 880, 960, -12, 26 },
	{ "timber seam row", 4300, 4390, 880, 960, -29, 6 },
	{ "bench", 4120, 4180, 736, 800, 2, 6 },
	{ "ramp, timber to vault", 4330, 4400, 960, 1120, -70, 46 },
	{ "vault floor", 4330, 4420, 1100, 1180, -113, 8 },
}

local function part(x: number, y: number, z: number)
	if type(x) ~= "number" or type(y) ~= "number" or type(z) ~= "number"
		or x ~= x or y ~= y or z ~= z
		or math.abs(x) == math.huge or math.abs(y) == math.huge or math.abs(z) == math.huge then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = "RouteFilled"
	p.Anchored = true
	p.CanTouch = false
	-- Pass 46: a 4.8 slab on a 4 grid cell reached 0.4 past the hole into the next cell and over
	-- any open edge beside it. One slab per cell, no overhang.
	p.Size = Vector3.new(GRID, 1, GRID)
	p.Position = Vector3.new(x, y - 0.5, z)
	p.Material = Enum.Material.Slate
	p.Color = Color3.fromRGB(78, 74, 70)
	p.Parent = workspace
	return p
end

-- Pass 92 guard: a region whose floor guess is wrong reports nearly every cell as a gap, and a fill run would
-- then scatter slabs in the air. Refuse to fill a region whose gap share is over a third, and say so.
local FILL_SHARE_LIMIT = 0.34

function RouteScan.run(fill: boolean?)
	if fill ~= true then
		fill = nil
	end
	local found, filled = 0, 0
	local report = {}
	for _, region in ipairs(REGIONS) do
		local name, x0, x1, z0, z1, floor, up = region[1], region[2], region[3], region[4], region[5], region[6], region[7]
		local cells, gaps = 0, 0
		-- Pass 46: count the whole region first. The old single pass started filling the first gaps
		-- before the share crossed the limit, leaving slabs in a region whose floor guess was wrong.
		local gapsAt = {}
		local x = x0
		while x <= x1 do
			local z = z0
			while z <= z1 do
				cells += 1
				local params = RaycastParams.new()
				params.RespectCanCollide = true
				params.IgnoreWater = true
				params.FilterType = Enum.RaycastFilterType.Exclude
				params.FilterDescendantsInstances = {}
				local hit = workspace:Raycast(Vector3.new(x, floor + up + 12, z), Vector3.new(0, -(up + 40), 0), params)
				local ok = hit and math.abs(hit.Position.Y - floor) <= TOLERANCE
				if not ok then
					gaps += 1
					found += 1
					table.insert(gapsAt, { x = x, z = z })
				end
				z += GRID
			end
			x += GRID
		end
		if fill and cells > 0 and (gaps / cells) <= FILL_SHARE_LIMIT then
			for _, cell in ipairs(gapsAt) do
				part(cell.x, floor, cell.z)
				filled += 1
			end
		end
		local share = if cells > 0 then gaps / cells else 0
		table.insert(report, string.format("%s cells=%d gaps=%d share=%.0f%%%s", name, cells, gaps, share * 100,
			if fill and share > FILL_SHARE_LIMIT then " FILL REFUSED, floor guess wrong" else ""))
	end
	print(string.format("[Route] grid %d studs: gaps found %d, gaps filled %d", GRID, found, filled))
	for _, line in ipairs(report) do
		print("[Route] " .. line)
	end
	return found, filled, report
end

return RouteScan
