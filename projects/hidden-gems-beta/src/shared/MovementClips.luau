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
	local running = speed >= MovementClips.RunThreshold
	local prefix = running and "Run" or "Walk"
	local reference = running and MovementClips.RunAnimSpeed or MovementClips.WalkAnimSpeed

	local flatWish = Vector3.new(wishWorld.X, 0, wishWorld.Z)
	if flatWish.Magnitude < 0.05 then
		return MovementClips.R6[prefix .. "Forward"], 1
	end
	local flatFacing = Vector3.new(facing.X, 0, facing.Z).Unit
	local dir = flatWish.Unit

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
