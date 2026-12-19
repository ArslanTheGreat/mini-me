--!nonstrict
-- ReplicatedStorage/Shared/PickaxeIK
-- R6-only compatibility stub. Stock R6 has one arm block (`Right Arm`) with no elbow or hand
-- chain, so the swing is written directly on the `Right Shoulder` Motor6D by `PickaxeSwing.playR6`.
-- The old multi-part IK route is gone; kept as a disabled module so old loads do nothing.

local PickaxeIK = {}

PickaxeIK.ENABLED = false
PickaxeIK.CHAIN = { "Right Arm" }
PickaxeIK.TARGET_NAME = "HG_IKTarget"
PickaxeIK.CONTROL_NAME = "HG_IKControl"
PickaxeIK.CLIP_FRAMES = 20
PickaxeIK.CLIP_SECONDS = 20 / 30

function PickaxeIK.attach(character)
	return nil, "disabled: R6 swing uses PickaxeSwing.playR6"
end

function PickaxeIK.clear(character)
	if not character then
		return
	end
	-- Pass 26 round 13: a non-Instance character must not be indexed for its root.
	if typeof(character) ~= "Instance" then
		return
	end
	local root = character:FindFirstChild("HumanoidRootPart")
	-- Pass 51 round 04: a non-string TARGET_NAME must not reach FindFirstChild.
	if type(PickaxeIK.TARGET_NAME) ~= "string" then
		PickaxeIK.TARGET_NAME = "HG_IKTarget"
	end
	local target = root and root:FindFirstChild(PickaxeIK.TARGET_NAME)
	if target then
		target:Destroy()
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	-- Pass 51 round 05: a non-string CONTROL_NAME must not reach FindFirstChild.
	if type(PickaxeIK.CONTROL_NAME) ~= "string" then
		PickaxeIK.CONTROL_NAME = "HG_IKControl"
	end
	local control = humanoid and humanoid:FindFirstChild(PickaxeIK.CONTROL_NAME)
	if control then
		control:Destroy()
	end
end

return PickaxeIK
