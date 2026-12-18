--!nonstrict
-- ServerScriptService/BetaServer/MineMap
-- Pass 65: the mine tells the truth. This module measures the real mine instead of assuming it: the
-- floor bands, the seam cores, the lift, and whether a player can walk from the mouth to the deep tier.
-- It prints what it finds and it moves nothing.

local MineMap = {}

local FLOOR_RAY = RaycastParams.new()
FLOOR_RAY.RespectCanCollide = true
FLOOR_RAY.IgnoreWater = true

local function floorAt(x, z, fromY)
	if type(x) ~= "number" or type(z) ~= "number" or type(fromY) ~= "number"
		or x ~= x or z ~= z or fromY ~= fromY
		or math.abs(x) == math.huge or math.abs(z) == math.huge or math.abs(fromY) == math.huge then
		return nil
	end
	local hit = workspace:Raycast(Vector3.new(x, fromY, z), Vector3.new(0, -(fromY + 200), 0), FLOOR_RAY)
	return hit and hit.Position.Y or nil
end

function MineMap.start()
	-- 1. the floor bands, from a grid of downward rays
	local bands = {}
	for x = 3960, 4300, 20 do
		for z = 460, 800, 20 do
			local y = floorAt(x, z, 60)
			if y then
				local key = math.floor(y / 10) * 10
				local b = bands[key]
				if not b then
					b = { n = 0, minx = 9999, maxx = -9999, minz = 9999, maxz = -9999 }
					bands[key] = b
				end
				b.n += 1
				b.minx = math.min(b.minx, x)
				b.maxx = math.max(b.maxx, x)
				b.minz = math.min(b.minz, z)
				b.maxz = math.max(b.maxz, z)
			end
		end
	end
	local keys = {}
	for k, b in pairs(bands) do
		if b.n >= 3 then
			table.insert(keys, k)
		end
	end
	table.sort(keys, function(a, b)
		return a > b
	end)
	for _, k in ipairs(keys) do
		local b = bands[k]
		print(string.format("[Mine] tier y %d: %d floor points, x %d..%d, z %d..%d", k, b.n, b.minx, b.maxx, b.minz, b.maxz))
	end

	-- 2. the seam cores, the lift and the deep well, by their real parts
	local seams, lift, well = {}, {}, {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") then
			local n = string.lower(d.Name)
			if string.find(n, "node_seam") then
				table.insert(seams, d)
			elseif string.find(n, "shaft") and d.Position.Y < 0 then
				table.insert(lift, d)
			elseif string.find(n, "deep well") or string.find(n, "deepwell") then
				table.insert(well, d)
			end
		end
	end
	local sx, sy, sz = 0, 0, 0
	for _, d in ipairs(seams) do
		sx += d.Position.X
		sy += d.Position.Y
		sz += d.Position.Z
	end
	if #seams > 0 then
		sx, sy, sz = sx / #seams, sy / #seams, sz / #seams
		print(string.format("[Mine] seam cores: %d at (%.0f, %.0f, %.0f), floor under them at y %.0f",
			#seams, sx, sy, sz, floorAt(sx, sz, sy + 20) or -999))
	end
	if #lift > 0 then
		local l = lift[1]
		print(string.format("[Mine] lift: %d parts, lowest at (%.0f, %.0f, %.0f)", #lift, l.Position.X, l.Position.Y, l.Position.Z))
	end
	if #well > 0 then
		local w = well[1]
		print(string.format("[Mine] deep well: %d parts, at (%.0f, %.0f, %.0f)", #well, w.Position.X, w.Position.Y, w.Position.Z))
	else
		print("[Mine] deep well: no part carries that name")
	end

	-- 3. can a player walk from the mouth to the deep tier? look for a stair, ramp or ladder between
	local mouth = Vector3.new(4000, 12, 745)
	local deepText = "unknown (no seam cores)"
	if #seams > 0 then
		deepText = string.format("(%.0f, %.0f, %.0f), drop %.0f studs", sx, sy, sz, mouth.Y - sy)
	end
	local links = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and d.Position.Y < 2 and d.Position.Y > -118 then
			local n = string.lower(d.Name)
			if string.find(n, "stair") or string.find(n, "ramp") or string.find(n, "ladder") or string.find(n, "lift") or string.find(n, "cage") then
				if (d.Position - mouth).Magnitude < 260 then
					table.insert(links, d)
				end
			end
		end
	end
	print(string.format("[Mine] mouth at (%.0f, %.0f, %.0f), deep tier %s",
		mouth.X, mouth.Y, mouth.Z, deepText))
	print(string.format("[Mine] stair, ramp or lift parts between the mouth and the deep tier: %d", #links))
	if #links == 0 then
		print("[Mine] REACHABILITY: no walking link found. The deep tier is a real floor but a player cannot walk to it from the mouth.")
	else
		for i = 1, math.min(#links, 6) do
			local d = links[i]
			print(string.format("[Mine] link %d: %s at (%.0f, %.0f, %.0f)", i, d.Name, d.Position.X, d.Position.Y, d.Position.Z))
		end
	end
	return #keys
end

return MineMap
