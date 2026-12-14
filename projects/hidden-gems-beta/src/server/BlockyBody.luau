--!nonstrict
-- ServerScriptService/BetaServer/BlockyBody
-- Pass 171: one body for every player - the blocky R15 rig, a smile face, and the numbers that keep its feet
-- on the ground. Read `hidden-gems/AVATAR-BODIES.md` for why this route and not the others.
--
-- WHAT IT DOES
--   1. Turns the player's own appearance off, so no hat, bundle or clothing can land on the body.
--   2. On every spawn it sets `Humanoid.HipHeight` from `Config.BLOCKY_BODY.hipHeight`, so the same rig stands
--      on the same ground plane for every player, at every spawn and respawn.
--   3. Draws the smile as a `Decal` named `face` on `Head`. The decal is ours: nothing applies a
--      `HumanoidDescription` to this rig, so the face cannot be overwritten.
--   4. Makes sure `RightHand` carries a `RightGripAttachment`. The pickaxe welds to that part, and a rig
--      without it leaves the tool unwelded in mid-air.
--
-- PASS 191: WHICH RIG. `StarterPlayer.StarterCharacter` is the stock blocky R15 rig, built with
-- `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R15)` and turned from
-- `AnimationConstraint` joints into `Motor6D` (this place hands back the constraint joints, and a script cannot
-- move those). Every joint is a `Motor6D`: Root, Waist, Neck, LeftShoulder, LeftElbow, LeftWrist, LeftHip,
-- LeftKnee, LeftAnkle, mirrored. TO PUT THE OLD IMPORTED RIG BACK, in one line:
--   game:GetService("StarterPlayer").StarterCharacter:Destroy()
--   game:GetService("ServerStorage").HG_LegacyImportedRig.Parent = game:GetService("StarterPlayer")
--   game:GetService("ServerStorage").HG_LegacyImportedRig.Name = "StarterCharacter"
--
-- WHAT IT LEAVES ALONE
--   Walk 18 and sprint 26 stay in `Config.walkSpeed` and `Config.sprintSpeed`; `MovePose` owns the pose,
--   `PickaxeIK` owns the right arm, `AvatarJointUpgrade` stays on and `PickaxeMotorChain.ENABLED` stays false.
--   The rig itself is the Studio `StarterCharacter`; this file is the guard, not the model.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local StarterPlayer = game:GetService("StarterPlayer")

local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))

local BlockyBody = {}

local BODY = Config.BLOCKY_BODY or {}

-- Two numbers, one place: the hip height the feet are solved against and the face they look at you with.
BlockyBody.HIP_HEIGHT = BODY.hipHeight or 2.0
BlockyBody.FACE = BODY.face or "rbxasset://textures/face.png"

-- Put the smile on the head. A decal named `face` is what a `HumanoidDescription.Face` would draw, without the
-- description: no asset lookup, no rewrite on respawn.
function BlockyBody.dress(character)
	local head = character:FindFirstChild("Head")
	if head and head:IsA("BasePart") then
		local face = head:FindFirstChild("face") or head:FindFirstChild("Face")
		if not (face and face:IsA("Decal")) then
			face = Instance.new("Decal")
			face.Name = "face"
			face.Parent = head
		end
		face.Texture = BlockyBody.FACE
		face.Face = Enum.NormalId.Front
	end
	-- The pickaxe welds here. A rig with no attachment drops the tool.
	local hand = character:FindFirstChild("RightHand")
	if hand and hand:IsA("BasePart") then
		if not hand:FindFirstChild("RightGripAttachment") then
			local grip = Instance.new("Attachment")
			grip.Name = "RightGripAttachment"
			grip.Parent = hand
		end
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.HipHeight = BlockyBody.HIP_HEIGHT
	end
	return true
end

function BlockyBody.start()
	if BODY.enabled == false then
		return false
	end
	-- No clothes, hats, body colours or packages from the player's own avatar.
	StarterPlayer.LoadCharacterAppearance = false
	local function hook(player)
		player.CharacterAdded:Connect(function(character)
			character:WaitForChild("Humanoid", 10)
			local head = character:WaitForChild("Head", 10)
			if head then
				BlockyBody.dress(character)
			end
		end)
		if player.Character then
			BlockyBody.dress(player.Character)
		end
	end
	for _, player in ipairs(Players:GetPlayers()) do
		hook(player)
	end
	Players.PlayerAdded:Connect(hook)
	print(string.format("[BlockyBody] one body for all: hip height %.2f, face %s, RightHand grip kept",
		BlockyBody.HIP_HEIGHT, BlockyBody.FACE))
	return true
end

return BlockyBody
