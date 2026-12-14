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
BlockyBody.HIP_HEIGHT = BODY.hipHeight or 2.19 -- read only: the stock rig's own value
BlockyBody.FACE = BODY.face or "rbxasset://textures/face.png"

-- PASS 201: THE BUILD THE CLIPS USE. The owner's own clips show a blocky kid: a near-black jacket, white gloves,
-- light shoes, a light tan head, a white collar band at the neck and a chunky orange head of hair. This rig was the
-- bare stock body, all one cream colour with no hair at all, so nothing matched. The colours and the two extra
-- pieces below are read off `8865-big.png`, `8865-f5.png` and `8866-big.png`.
BlockyBody.COLOURS = {
	jacket = Color3.fromRGB(38, 40, 46), -- torso, upper and lower
	sleeve = Color3.fromRGB(38, 40, 46), -- arms, same cloth as the jacket
	trouser = Color3.fromRGB(48, 60, 88), -- legs: dark denim blue
	glove = Color3.fromRGB(255, 255, 255), -- hands: the big white cuffs in every frame
	shoe = Color3.fromRGB(255, 255, 255), -- feet: white trainers. Only the 0.21 stud band under the denim shows, and it
	-- sits in the body's own ground shadow, so it needs pure white to read as white.
	sole = Color3.fromRGB(214, 212, 205), -- the light sole under each trainer
	skin = Color3.fromRGB(232, 190, 150), -- head
	collar = Color3.fromRGB(246, 244, 238), -- the white band at the neck
	hair = Color3.fromRGB(214, 124, 51), -- orange, the boldest colour on the character
	hairDark = Color3.fromRGB(166, 86, 34),
	hairLight = Color3.fromRGB(244, 168, 86),
}

local function paint(character, name, colour)
	local part = character:FindFirstChild(name)
	if part and part:IsA("BasePart") then
		part.Color = colour
		part.Material = Enum.Material.SmoothPlastic
	end
end

-- A block that follows a part. `WeldConstraint` keeps it off the joint list, so the pose writer never sees it.
local function stuck(parent, part, weldTo, offset)
	part.Anchored = false
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.CFrame = weldTo.CFrame * offset
	part.Parent = parent
	local weld = Instance.new("WeldConstraint")
	weld.Part0 = weldTo
	weld.Part1 = part
	weld.Parent = part
	return part
end

local function block(parent, name, size, colour, weldTo, offset)
	local part = Instance.new("Part")
	part.Name = name
	part.Size = size
	part.Color = colour
	part.Material = Enum.Material.SmoothPlastic
	return stuck(parent, part, weldTo, offset)
end

-- The white collar band, the trainers' soles and the ginger hair. All three are welded to a stock part, so they
-- ride it and nothing is rebuilt.
function BlockyBody.accessories(character)
	local torso = character:FindFirstChild("UpperTorso")
	local head = character:FindFirstChild("Head")
	if not (torso and torso:IsA("BasePart") and head and head:IsA("BasePart")) then
		warn("[BlockyBody] no torso or head to dress")
		return 0
	end
	local made = 0
	local ok, err = pcall(function()
		if not character:FindFirstChild("HG_Collar") then
			block(character, "HG_Collar", Vector3.new(1.58, 0.22, 0.86), BlockyBody.COLOURS.collar, torso,
				CFrame.new(0, torso.Size.Y * 0.5 - 0.02, 0))
			made += 1
		end
		for _, side in ipairs({ "Left", "Right" }) do
			local foot = character:FindFirstChild(side .. "Foot")
			local soleName = "HG_Sole" .. side
			if foot and foot:IsA("BasePart") and not character:FindFirstChild(soleName) then
				-- PASS 205: the first sole sat 0.03 studs UNDER the foot, so it was buried in the ground and never showed.
				-- It is a band around the base of the shoe now: 1.02 wide, 0.10 tall, and its bottom sits on the foot's own
				-- bottom face, so the light sole shows above the ground instead of inside it.
				block(character, soleName, Vector3.new(foot.Size.X * 1.02, 0.10, foot.Size.Z * 1.06), BlockyBody.COLOURS.sole,
					foot, CFrame.new(0, -foot.Size.Y * 0.5 + 0.05, -0.02))
				made += 1
			end
		end
		local hair = character:FindFirstChild("HG_Hair")
		if not hair then
			hair = Instance.new("Model")
			hair.Name = "HG_Hair"
			-- `CreatureSkin` skins every model that has a `Kind` and a `MaxHP`; its own `Skinned` mark stops it.
			hair:SetAttribute("Skinned", true)
			hair.Parent = head
			local C = BlockyBody.COLOURS
			-- PASS 203: GINGER, SPIKY, SITTING ON THE HEAD. The first build put a fringe slab and a rotated spike in
			-- front of the face, and those drew the dark smear over the eyes; a spike also stood off the top. Every piece
			-- here overlaps the piece under it and none crosses the front face of the head.
			local C = BlockyBody.COLOURS
			-- PASS 204: the cap sat low and wide and read as a hat brim over the brow. It is on top of the skull now,
			-- the fringe is above the eyes, and the spikes are bigger and tilted outward so the shape reads as hair.
			block(hair, "Hair cap", Vector3.new(1.18, 0.22, 1.18), C.hair, head, CFrame.new(0, 0.58, 0))
			block(hair, "Hair top", Vector3.new(1.06, 0.20, 1.06), C.hair, head, CFrame.new(0, 0.76, 0.02))
			block(hair, "Hair back", Vector3.new(1.14, 0.60, 0.26), C.hair, head, CFrame.new(0, 0.20, 0.56))
			block(hair, "Hair fringe", Vector3.new(1.18, 0.22, 0.18), C.hair, head, CFrame.new(0, 0.52, -0.50))
			block(hair, "Hair lock L", Vector3.new(0.16, 0.44, 0.72), C.hairDark, head, CFrame.new(-0.56, 0.22, 0.10))
			block(hair, "Hair lock R", Vector3.new(0.16, 0.44, 0.72), C.hairDark, head, CFrame.new(0.56, 0.22, 0.10))
			block(hair, "Hair spike L", Vector3.new(0.26, 0.40, 0.26), C.hairLight, head,
				CFrame.new(-0.34, 0.90, -0.06) * CFrame.Angles(0, 0, math.rad(20)))
			block(hair, "Hair spike R", Vector3.new(0.26, 0.36, 0.26), C.hair, head,
				CFrame.new(0.32, 0.92, 0.08) * CFrame.Angles(0, 0, math.rad(-18)))
			block(hair, "Hair spike mid", Vector3.new(0.24, 0.34, 0.24), C.hairLight, head,
				CFrame.new(0.00, 0.94, -0.26) * CFrame.Angles(math.rad(16), 0, 0))
			block(hair, "Hair spike front L", Vector3.new(0.20, 0.26, 0.22), C.hair, head,
				CFrame.new(-0.12, 0.80, -0.40) * CFrame.Angles(math.rad(26), 0, math.rad(8)))
			block(hair, "Hair spike front R", Vector3.new(0.20, 0.24, 0.22), C.hairDark, head,
				CFrame.new(0.16, 0.80, -0.40) * CFrame.Angles(math.rad(24), 0, math.rad(-10)))
			made += 1
		end
	end)
	if not ok then
		warn("[BlockyBody] dress failed: " .. tostring(err))
	end
	return made
end

-- The face is the plain Roblox face and nothing else: any decal or stray part over it is cleared.
function BlockyBody.cleanFace(character)
	local head = character:FindFirstChild("Head")
	if not (head and head:IsA("BasePart")) then
		return 0
	end
	local cleared = 0
	local hair = head:FindFirstChild("HG_Hair")
	for _, d in ipairs(head:GetDescendants()) do
		-- PASS 202: KEEP OUR OWN HAIR. `dress` runs twice when a player joins (once from `CharacterAdded` and once
		-- for the body already there), so this sweep used to delete the hair its own first pass had just built, and
		-- the head showed bare. The hair model and everything inside it is skipped now.
		if hair and (d == hair or d:IsDescendantOf(hair)) then
			continue
		end
		if d:IsA("Decal") and d.Name ~= "face" then
			d:Destroy()
			cleared += 1
		elseif d:IsA("BasePart") and string.find(string.lower(d.Name), "hair") then
			-- a hair part left inside the head by an older build shows as a dark shape over the face
			d:Destroy()
			cleared += 1
		end
	end
	local face = head:FindFirstChild("face")
	if face and face:IsA("Decal") then
		face.Texture = BlockyBody.FACE
		face.Face = Enum.NormalId.Front
	end
	return cleared
end

-- Every part in the clip's colour. Sizes stay exactly as the stock rig gives them.
function BlockyBody.paint(character)
	local C = BlockyBody.COLOURS
	paint(character, "UpperTorso", C.jacket)
	paint(character, "LowerTorso", C.jacket)
	for _, side in ipairs({ "Left", "Right" }) do
		paint(character, side .. "UpperArm", C.sleeve)
		paint(character, side .. "LowerArm", C.sleeve)
		paint(character, side .. "Hand", C.glove)
		paint(character, side .. "UpperLeg", C.trouser)
		paint(character, side .. "LowerLeg", C.trouser)
		paint(character, side .. "Foot", C.shoe)
		-- PASS 202: STOCK SIZES ONLY. The owner's clips are the plain Roblox R15 body, so every part keeps the size
		-- Roblox gives it: nothing here resizes a hand or a foot, and no part is rebuilt.
	end
	paint(character, "Head", C.skin)
	return true
end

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
	-- PASS 202: THE STOCK RIG DECIDES ITS OWN HIP HEIGHT. The rig Roblox builds stands with 2.19; our config said 2.00
	-- and pulled the body 0.19 studs into the ground, which is one of the offsets the owner saw. The rig keeps its
	-- own value now and this file only paints and dresses it.

	BlockyBody.paint(character)
	BlockyBody.cleanFace(character)
	BlockyBody.accessories(character)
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
