--!nonstrict
-- ServerScriptService/BetaServer/SeamWalk
-- Pass 147: where a creature body may stand. Pure numbers, no Roblox API, so
-- `scripts/test/test_seam_walk.py` runs this exact file headless.
--
-- The rule: a body never ends closer than CLEAR studs to a seam, flat. Before this, a refused step simply
-- held position, and a body was measured 3.90 studs from a seam - 0.10 inside the rule - because holding is
-- not a choice, it is a stop.
--
-- The order of choices for one step of length |w| from (px, pz):
--   1. the wanted step
--   2. a slide along the seam, one way   (the tangent of the wanted step)
--   3. a slide along the seam, the other way
--   4. a step away, toward home
--   5. the best of eight directions, whichever is clearest (the escape)
--   6. hold, only when none of the five is clear and none is clearer than standing still
--
-- Every choice is clamped to the body's own area first, so a body never leaves its area to dodge a seam.

local SeamWalk = {}

SeamWalk.CLEAR = 4
SeamWalk.NEIGHBOURS = 8

local function finite(v)
	return type(v) == "number" and v == v and math.abs(v) ~= math.huge
end

local function clamp(hx, hz, x, z, range)
	local dx, dz = x - hx, z - hz
	local flat = math.sqrt(dx * dx + dz * dz)
	if flat <= range or flat < 1e-6 then
		return x, z
	end
	return hx + dx / flat * range, hz + dz / flat * range
end

-- How far (x, z) is from the nearest seam, flat. A body at the centre of a seam reads 0.
function SeamWalk.clearance(x, z, seams)
	if type(seams) ~= "table" then
		seams = {}
	end
	if not finite(x) or not finite(z) then
		return 0
	end
	if x ~= x or z ~= z or x == math.huge or x == -math.huge or z == math.huge or z == -math.huge then
		return 0
	end
	local best = math.huge
	for _, seam in ipairs(seams or {}) do
		if type(seam) == "table" and finite(seam.x) and finite(seam.z) then
			local dx, dz = seam.x - x, seam.z - z
			local gap = math.sqrt(dx * dx + dz * dz)
			if gap < best then
				best = gap
			end
		end
	end
	return best
end

-- The next point for a body at (px, pz) that wants to move by (wx, wz).
-- Returns nx, nz, kind, clearance. `kind` is one of: step, slide, away, escape, hold.
function SeamWalk.next(px, pz, wx, wz, hx, hz, range, seams, clear)
	if type(seams) ~= "table" then
		seams = {}
	end
	if not finite(px) or not finite(pz) then
		if finite(hx) and finite(hz) then
			return hx, hz, "hold", SeamWalk.clearance(hx, hz, seams)
		end
		return 0, 0, "hold", 0
	end
	if not finite(wx) or not finite(wz) or not finite(hx) or not finite(hz) or not finite(range) or range <= 0 then
		return px, pz, "hold", SeamWalk.clearance(px, pz, seams)
	end
	if clear ~= nil and (not finite(clear) or clear < 0) then
		clear = nil
	end
	local need = clear or SeamWalk.CLEAR
	local length = math.sqrt(wx * wx + wz * wz)
	if length ~= length or length == math.huge then
		return px, pz, "hold", SeamWalk.clearance(px, pz, seams)
	end

	local function try(x, z)
		local nx, nz = clamp(hx, hz, x, z, range)
		local gap = SeamWalk.clearance(nx, nz, seams)
		if gap + 1e-6 >= need then
			return nx, nz, gap
		end
		return nil
	end

	if length > 1e-6 then
		-- 1. the wanted step
		local nx, nz, gap = try(px + wx, pz + wz)
		if nx then
			return nx, nz, "step", gap
		end
		-- 2 and 3. the two tangents: a slide along the seam, not into it
		local tx, tz = -wz / length * length, wx / length * length
		nx, nz, gap = try(px + tx, pz + tz)
		if nx then
			return nx, nz, "slide", gap
		end
		nx, nz, gap = try(px - tx, pz - tz)
		if nx then
			return nx, nz, "slide", gap
		end
		-- 4. away, toward home
		local ax, az = hx - px, hz - pz
		local away = math.sqrt(ax * ax + az * az)
		if away > 1e-6 then
			nx, nz, gap = try(px + ax / away * length, pz + az / away * length)
			if nx then
				return nx, nz, "away", gap
			end
		end
		-- 5. the escape: the clearest of eight directions at the same length. This is the one that turns a
		-- stop into a move when the seam sits straight ahead and both slides are inside it too.
		local bestX, bestZ, bestGap = nil, nil, SeamWalk.clearance(px, pz, seams)
		for index = 1, SeamWalk.NEIGHBOURS do
			local angle = (index - 1) / SeamWalk.NEIGHBOURS * math.pi * 2
			local ex, ez = math.cos(angle) * length, math.sin(angle) * length
			local cx, cz = clamp(hx, hz, px + ex, pz + ez, range)
			local escapeClear = SeamWalk.clearance(cx, cz, seams)
			if escapeClear > bestGap + 1e-6 then
				bestX, bestZ, bestGap = cx, cz, escapeClear
			end
		end
		if bestX and bestGap + 1e-6 >= need then
			return bestX, bestZ, "escape", bestGap
		end
	end
	-- 6. hold: nothing above is clear, or the body may not move at all
	return px, pz, "hold", SeamWalk.clearance(px, pz, seams)
end

-- The nearest clear point to (x, z): walk toward home in half-stud steps first, then try eight directions
-- one stud out and take the clearest. Used as the last word after anything else has moved a body - the walk,
-- the pull back into the area, a call hop. Returns nx, nz, clearance. If nothing within reach is clear, the
-- clearest point found is returned, so a body never jumps further from home for nothing.
function SeamWalk.pullOut(x, z, hx, hz, range, seams, clear)
	if type(seams) ~= "table" then
		seams = {}
	end
	if type(x) ~= "number" or type(z) ~= "number" then
		if finite(hx) and finite(hz) then
			return hx, hz, SeamWalk.clearance(hx, hz, seams)
		end
		return 0, 0, 0
	end
	if x ~= x or z ~= z or x == math.huge or x == -math.huge or z == math.huge or z == -math.huge then
		if finite(hx) and finite(hz) then
			return hx, hz, SeamWalk.clearance(hx, hz, seams)
		end
		return 0, 0, 0
	end
	if not finite(x) or not finite(z) or not finite(hx) or not finite(hz) or not finite(range) or range <= 0 then
		return x, z, 0
	end
	if clear ~= nil and (not finite(clear) or clear < 0) then
		clear = nil
	end
	local need = clear or SeamWalk.CLEAR
	-- rings outward from where the body stands, 16 directions a ring, so the nearest clear point wins and a
	-- body moves as little as it can. A straight line toward home was not enough: with seams on both sides the
	-- whole line can stay inside 4.00 (14 of 96 cases measured that).
	local bestX, bestZ, bestGap = x, z, SeamWalk.clearance(x, z, seams)
	for ring = 1, 12 do
		local radius = ring * 0.5
		for index = 1, 16 do
			local angle = (index - 1) / 16 * math.pi * 2
			local cx, cz = clamp(hx, hz, x + math.cos(angle) * radius, z + math.sin(angle) * radius, range)
			local gap = SeamWalk.clearance(cx, cz, seams)
			if gap + 1e-6 >= need then
				return cx, cz, gap
			end
			if gap > bestGap + 1e-6 then
				bestX, bestZ, bestGap = cx, cz, gap
			end
		end
	end
	return bestX, bestZ, bestGap
end

return SeamWalk
