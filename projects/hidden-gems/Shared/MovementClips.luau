-- PASS 250: THE REAL 8-WAY SYSTEM, FROM MASTER'S MrWonderHow SOURCE. 8-way movement is done with three clips
-- per speed - forward, left, right - not by turning the hips. Backward is the forward clip played at negative
-- speed. The clip is chosen from the local input direction and the playback rate from the speed.
local MovementClips = {}

-- Ids copied from `Config.Animations.R6` in the source Master sent.
MovementClips.R6 = {
	WalkForward = 92307926610079,
	WalkLeft = 76537187704012,
	WalkRight = 125882460189284,
	RunForward = 134323491630358,
	RunLeft = 110743909266744,
	RunRight = 133512775543647,
	CrouchIdle = 76945728259095,
	CrouchForward = 85967316203116,
	CrouchLeft = 125981838369028,
	CrouchRight = 101256667195862,
	Jump = 94010974696741,
	InAir = 120371039496852,
	SoftLanding = 72377994918208,
	HardLanding = 128789140139340,
}

-- Speeds the clips were authored at, so the playback rate is honest.
MovementClips.WalkAnimSpeed = 18
MovementClips.RunAnimSpeed = 26
MovementClips.RunThreshold = 20

-- `Locomotion.updateAnimation` in one function: the prefix from the speed, the direction from the input, and the
-- sign that plays the forward clip backwards when he backs up.
function MovementClips.choose(speed: number, wishWorld: Vector3, facing: Vector3): (number, number)
	if type(speed) ~= "number" and type(speed) ~= "string" then speed = 0 end; speed = tonumber(speed) or 0; if speed ~= speed or math.abs(speed) == math.huge or speed < 0 then speed = 0 end
	local running = speed >= MovementClips.RunThreshold
	local prefix = running and "Run" or "Walk"
	local reference = running and MovementClips.RunAnimSpeed or MovementClips.WalkAnimSpeed

	local wish = if type(wishWorld) == "userdata" or type(wishWorld) == "table" then wishWorld else nil
	if type(wish) == "table" then if type(wish.X) ~= "number" and type(wish.X) ~= "string" then wish.X = 0 end; if type(wish.Z) ~= "number" and type(wish.Z) ~= "string" then wish.Z = 0 end end
	local wx = wish and tonumber(wish.X) or 0; if wx ~= wx or math.abs(wx) == math.huge then wx = 0 end
	local wz = wish and tonumber(wish.Z) or 0; if wz ~= wz or math.abs(wz) == math.huge then wz = 0 end
	local wScale = math.max(math.abs(wx), math.abs(wz))
	if wScale <= 0 then
		return MovementClips.R6[prefix .. "Forward"], 1
	end
	local wux, wuz = wx / wScale, wz / wScale
	local wm = math.sqrt(wux * wux + wuz * wuz)
	if wScale * wm < 0.05 then
		return MovementClips.R6[prefix .. "Forward"], 1
	end
	local dir = Vector3.new(wux / wm, 0, wuz / wm)

	local face = if type(facing) == "userdata" or type(facing) == "table" then facing else nil
	if type(face) == "table" then if type(face.X) ~= "number" and type(face.X) ~= "string" then face.X = 0 end; if type(face.Z) ~= "number" and type(face.Z) ~= "string" then face.Z = 0 end end
	local fx = face and tonumber(face.X) or 0; if fx ~= fx or math.abs(fx) == math.huge then fx = 0 end
	local fz = face and tonumber(face.Z) or 0; if fz ~= fz or math.abs(fz) == math.huge then fz = 0 end
	local fScale = math.max(math.abs(fx), math.abs(fz))
	local ufx, ufz = 0, -1
	if fScale > 0 then
		local nfx, nfz = fx / fScale, fz / fScale
		local fm = math.sqrt(nfx * nfx + nfz * nfz)
		ufx, ufz = nfx / fm, nfz / fm
	end
	local flatFacing = Vector3.new(ufx, 0, ufz)

	local right = flatFacing:Cross(Vector3.yAxis).Unit
	local forwardness = dir:Dot(flatFacing)
	local rightness = dir:Dot(right)

	local suffix, sign = "Forward", 1
	if forwardness < -0.4 then
		suffix, sign = "Forward", -1
	elseif rightness > 0.4 then
		suffix = "Right"
	elseif rightness < -0.4 then
		suffix = "Left"
	end
	local playback = math.clamp(speed / reference, 0.6, 1.6) * sign
	return MovementClips.R6[prefix .. suffix], playback
end

return MovementClips
