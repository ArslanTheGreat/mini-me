--!strict
-- Pure IK helpers. Roblox's IKControl does the deformation; these helpers decide the
-- safe foot target, look-at weight and 25-stud interest cone without instantiation.

local IKMath = {}

export type Point = { x: number, y: number, z: number }

function IKMath.clamp_foot(originY: number, hitY: number, verticalOffset: number, maxDrop: number): number
	local target = hitY + verticalOffset
	local lowest = originY - math.max(0, maxDrop)
	if target < lowest then
		return lowest
	end
	local highest = originY + math.max(0, maxDrop)
	if target > highest then
		return highest
	end
	return target
end

-- A -1..1 facing dot becomes a 0..1 weight that fades out beyond the interest cone.
function IKMath.look_weight(facingDot: number, coneDegrees: number): number
	local dot = math.clamp(facingDot, -1, 1)
	local threshold = math.cos(math.rad(math.clamp(coneDegrees, 1, 120)))
	if dot <= threshold then
		return 0
	end
	return math.clamp((dot - threshold) / (1 - threshold), 0, 1)
end

function IKMath.within_cone(distance: number, coneRange: number, facingDot: number, coneDegrees: number): boolean
	return distance > 0 and distance <= coneRange and IKMath.look_weight(facingDot, coneDegrees) > 0
end

function IKMath.smooth_weight(current: number, target: number, delta: number): number
	local alpha = math.clamp(delta * 8, 0, 1)
	return current + (target - current) * alpha
end

function IKMath.foot_offset(height: number): number
	return math.clamp(height * 0.5, 0.6, 1.35)
end

function IKMath.validate(): boolean
	local ok = true
	if IKMath.clamp_foot(10, 4, 1, 3) ~= 7 then
		ok = false
	end
	if IKMath.look_weight(1, 75) < 0.99 then
		ok = false
	end
	if IKMath.look_weight(-1, 75) ~= 0 then
		ok = false
	end
	return ok
end

return IKMath
