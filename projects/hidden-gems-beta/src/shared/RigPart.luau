--!nonstrict
-- ReplicatedStorage/Shared/RigPart
-- PASS 221: ONE PLACE THAT KNOWS BOTH RIGS. The player is R6 (Head, Torso, Left Arm, Right Arm, Left Leg,
-- Right Leg); many creatures are R15 or have neither. Every lookup that used to reach for an R15 part by name goes
-- through here, so a model without that part returns nil instead of raising "LowerTorso is not a valid member".
local RigPart = {}

-- R15 name -> R6 name. Anything not listed maps to itself.
RigPart.ALIAS = {
	LowerTorso = "Torso",
	UpperTorso = "Torso",
	LeftUpperArm = "Left Arm",
	RightUpperArm = "Right Arm",
	LeftLowerArm = "Left Arm",
	RightLowerArm = "Right Arm",
	LeftHand = "Left Arm",
	RightHand = "Right Arm",
	LeftUpperLeg = "Left Leg",
	RightUpperLeg = "Right Leg",
	LeftLowerLeg = "Left Leg",
	RightLowerLeg = "Right Leg",
	LeftFoot = "Left Leg",
	RightFoot = "Right Leg",
}

function RigPart.part(model, name)
	if not model or not name then
		return nil
	end
	local found = model:FindFirstChild(name)
	if found and found:IsA("BasePart") then
		return found
	end
	local alias = RigPart.ALIAS[name]
	if alias and alias ~= name then
		local other = model:FindFirstChild(alias)
		if other and other:IsA("BasePart") then
			return other
		end
	end
	return nil
end

-- A joint by name on either rig: Waist on R15, RootJoint on R6, and so on.
RigPart.JOINTS = {
	Root = { "Root", "RootJoint" },
	Waist = { "Waist", "RootJoint" },
	Neck = { "Neck" },
	LeftShoulder = { "LeftShoulder", "Left Shoulder" },
	RightShoulder = { "RightShoulder", "Right Shoulder" },
}

function RigPart.joint(model, key)
	local names = RigPart.JOINTS[key] or { key }
	for _, name in ipairs(names) do
		local found = model and model:FindFirstChild(name, true)
		if found and (found:IsA("Motor6D") or found:IsA("AnimationConstraint")) then
			return found
		end
	end
	return nil
end

return RigPart
