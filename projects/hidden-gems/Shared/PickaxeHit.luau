--!nonstrict
-- ReplicatedStorage/Shared/PickaxeHit
-- The Forge-style stat-driven hit (pass 336, TEST ONLY).
--
-- The swing pose is visual only. A swing that reaches its contact frame lands one hit when the
-- player is in range and the pickaxe power meets the seam or ore requirement. The pick head
-- position does not take part in the check: the locked R6 pose cannot bring the head to the
-- clip 8860 row 7 point, and the hit does not need it to (docs/PICKAXE-CONTACT-STUDY.md).
--
-- The numbers here are the ones the code already used:
--   timing  - the locked clip: 30 fps, 20 frames, contact frame 7 = 7/30 s, one hit per click
--   reach   - 13 studs, the same value as the tool Reach attribute and the client fallback
--   arc     - facing dot over 0.1, the same forward arc nearestSeam already tested
--   power   - the pick level (BETA_Pick / tool Tier through PickaxeLadder) against the seam's
--             `Pick` attribute (default 1). No new stat, no balance number changed.

local PickaxeClip = require(script.Parent:WaitForChild("PickaxeClip"))

local PickaxeHit = {}

PickaxeHit.FPS = PickaxeClip.FPS
PickaxeHit.FRAMES = PickaxeClip.LENGTH_FRAMES
PickaxeHit.CONTACT_FRAME = PickaxeClip.CONTACT_FRAME
PickaxeHit.CONTACT_TIME = PickaxeClip.CONTACT_TIME
PickaxeHit.REACH = 13
PickaxeHit.FACING_MIN = 0.1

-- A pick level or requirement as a whole number, never under 1. The same clamp the strike used.
-- Pass 335: `not (n >= 1)` also catches NaN, so a malformed value still clamps to 1 as the old
-- `math.max(1, math.floor(...))` strike clamp did instead of returning NaN.
function PickaxeHit.powerOf(value: any): number
	-- Pass 29 round 5: a non-number, non-string value must not be passed to tonumber.
	if type(value) ~= "number" and type(value) ~= "string" then
		value = 1
	end
	local n = tonumber(value)
	if not n or not (n >= 1) then
		return 1
	end
	-- Pass 23 round 5: an infinite power or requirement must read as 1, not pass every gate.
	if n == math.huge then
		return 1
	end
	return math.floor(n)
end

-- In range: the target is within reach and in front of the swing arc.
function PickaxeHit.inRange(distance: any, facing: any, reach: any?): boolean
	-- Pass 29 round 6: non-number, non-string reach, distance or facing must not be passed to tonumber.
	if type(reach) ~= "number" and type(reach) ~= "string" then
		reach = nil
	end
	if type(distance) ~= "number" and type(distance) ~= "string" then
		return false
	end
	if type(facing) ~= "number" and type(facing) ~= "string" then
		return false
	end
	-- Pass 48 round 01: a non-number, NaN, infinite or non-positive REACH must not poison the fallback reach.
	if type(PickaxeHit.REACH) ~= "number" or PickaxeHit.REACH ~= PickaxeHit.REACH or math.abs(PickaxeHit.REACH) == math.huge or PickaxeHit.REACH <= 0 then
		PickaxeHit.REACH = 13
	end
	local maxReach = tonumber(reach)
	-- Pass 7 round 3: a NaN or non-positive reach must fall back to the default reach.
	if not maxReach or not (maxReach > 0) then
		maxReach = PickaxeHit.REACH
	end
	-- Pass 10 round 18: an infinite reach must fall back to the default reach.
	if maxReach == math.huge then
		maxReach = PickaxeHit.REACH
	end
	local d = tonumber(distance)
	local f = tonumber(facing)
	if not d or not f then
		return false
	end
	-- Pass 10 round 18: negative, NaN or infinite distance or facing is not a hit.
	if d ~= d or f ~= f or d < 0 or d == math.huge or d == -math.huge or f == math.huge or f == -math.huge then
		return false
	end
	-- Pass 48 round 02: a non-number, NaN or infinite FACING_MIN must not error the facing compare.
	if type(PickaxeHit.FACING_MIN) ~= "number" or PickaxeHit.FACING_MIN ~= PickaxeHit.FACING_MIN or math.abs(PickaxeHit.FACING_MIN) == math.huge then
		PickaxeHit.FACING_MIN = 0.1
	end
	return d <= maxReach and f > PickaxeHit.FACING_MIN
end

-- Power: the pick level meets the seam or ore requirement.
function PickaxeHit.powerMeets(power: any, required: any): boolean
	return PickaxeHit.powerOf(power) >= PickaxeHit.powerOf(required)
end

-- The whole hit rule in one call: (ok, reason) where reason is "hit", "range" or "power".
function PickaxeHit.canHit(power: any, required: any, distance: any, facing: any, reach: any?): (boolean, string)
	if not PickaxeHit.inRange(distance, facing, reach) then
		return false, "range"
	end
	if not PickaxeHit.powerMeets(power, required) then
		return false, "power"
	end
	return true, "hit"
end

return PickaxeHit
