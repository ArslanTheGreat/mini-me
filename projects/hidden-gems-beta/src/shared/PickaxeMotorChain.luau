--!nonstrict
-- ReplicatedStorage/Shared/PickaxeMotorChain
-- R6-only compatibility stub. The player rig is stock R6 and the visible swing is written by
-- `PickaxeSwing.playR6` on the `Right Shoulder` Motor6D. The old non-R6 motor chain is gone.
-- Kept as a disabled module so old server/client loads of this name do nothing.

local PickaxeMotorChain = {}

PickaxeMotorChain.ENABLED = false
PickaxeMotorChain.JOINTS = {
	{ joint = "Right Shoulder", part = "Right Arm", parent = "Torso" },
	{ joint = "RootJoint", part = "HumanoidRootPart", parent = "Torso" },
}

function PickaxeMotorChain.attach(character)
	return nil, "disabled: R6 swing uses PickaxeSwing.playR6"
end

function PickaxeMotorChain.apply(chain, pose, elapsed)
	return 0
end

function PickaxeMotorChain.finish(character, frames)
	return false
end

function PickaxeMotorChain.clear(character)
	return false
end

return PickaxeMotorChain
