--!nonstrict
-- ReplicatedStorage/Shared/PickaxeIK
-- R6 only. The R6 arm is one block (`Right Arm`), so the swing has no IK path: `PickaxeSwing` writes the R6
-- `Right Shoulder` Motor6D directly. This module keeps its old timing and clean sample maths, and its attach
-- call returns nil on the R6 rig.

local PickaxeIK = {}

PickaxeIK.ENABLED = false
PickaxeIK.CLIP_FRAMES = 20
PickaxeIK.CLIP_SECONDS = 20 / 30
PickaxeIK.BLADE_SIGN = -1

-- frame, hand position in the root's frame, and the direction the blade points in the root's frame.
PickaxeIK.PATH = {
	{ frame = 4, pos = Vector3.new(0.75, 1.55, 0.85), aim = Vector3.new(0, 1, 0.55) }, -- chamber: up and behind
	{ frame = 7, pos = Vector3.new(0.55, -0.30, -1.55), aim = Vector3.new(0, -0.75, -1) }, -- contact: low, forward
	{ frame = 12, pos = Vector3.new(0.45, -0.70, -1.15), aim = Vector3.new(0, -1, -0.35) }, -- follow: lower still
}

local function smooth(k: number): number
	return k * k * (3 - 2 * k)
end

-- The hand's place and the blade's aim at a moment of the clip, in the root's frame. Pure numbers, no instances.
function PickaxeIK.sample(time: number, restPos: Vector3, restAim: Vector3, out)
	local t = math.clamp(time, 0, PickaxeIK.CLIP_SECONDS)
	local rows = PickaxeIK.PATH
	local first = rows[1]
	local last = rows[#rows]
	local pos, aim
	if t <= first.frame / 30 then
		local k = smooth(math.clamp(t / (first.frame / 30), 0, 1))
		pos = restPos:Lerp(first.pos, k)
		aim = restAim:Lerp(first.aim, k)
	elseif t >= last.frame / 30 then
		local k = smooth(math.clamp((t - last.frame / 30) / ((PickaxeIK.CLIP_FRAMES - last.frame) / 30), 0, 1))
		pos = last.pos:Lerp(restPos, k)
		aim = last.aim:Lerp(restAim, k)
	else
		for i = 1, #rows - 1 do
			local a = rows[i]
			local b = rows[i + 1]
			local ta = a.frame / 30
			local tb = b.frame / 30
			if t >= ta and t <= tb then
				local k = smooth(if tb > ta then (t - ta) / (tb - ta) else 1)
				pos = a.pos:Lerp(b.pos, k)
				aim = a.aim:Lerp(b.aim, k)
				break
			end
		end
	end
	out = out or {}
	out.pos = pos or restPos
	out.aim = aim or restAim
	return out
end

function PickaxeIK.attach(_character)
	return nil, "R6 rig: swing writes the R6 Right Shoulder directly"
end

function PickaxeIK.setPose(_state, _time)
	return nil
end

function PickaxeIK.clear(_character)
	return false
end

return PickaxeIK
