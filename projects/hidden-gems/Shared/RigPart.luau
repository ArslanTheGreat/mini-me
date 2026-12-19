--!nonstrict
-- ReplicatedStorage/Shared/RigPart
-- R6-only rig lookup. The player rig is stock R6: `Head`, `Torso`, `Left Arm`, `Right Arm`,
-- `Left Leg`, `Right Leg`, with `Motor6D` joints (`RootJoint`, `Neck`, `Left Shoulder`,
-- `Right Shoulder`, `Left Hip`, `Right Hip`). There is no non-R6 fallback here.

local RigPart = {}

function RigPart.part(model, name)
	if typeof(model) ~= "Instance" or type(name) ~= "string" then
		return nil
	end
	if name == "" then
		return nil
	end
	local found = model:FindFirstChild(name)
	if found and found:IsA("BasePart") then
		return found
	end
	return nil
end

RigPart.JOINTS = {
	Root = { "RootJoint" },
	Waist = { "RootJoint" },
	Neck = { "Neck" },
	LeftShoulder = { "Left Shoulder" },
	RightShoulder = { "Right Shoulder" },
}

function RigPart.joint(model, key)
	if typeof(model) ~= "Instance" or type(key) ~= "string" then
		return nil
	end
	if key == "" then
		return nil
	end
	local names = RigPart.JOINTS[key] or { key }
	if type(names) ~= "table" then
		names = { key }
	end
	for _, name in ipairs(names) do
		local found = model and model:FindFirstChild(name, true)
		if found and found:IsA("Motor6D") then
			return found
		end
	end
	return nil
end

return RigPart
