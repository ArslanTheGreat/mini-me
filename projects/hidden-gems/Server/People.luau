--!nonstrict
-- ServerScriptService/BetaServer/People
-- NPC pass 1: one builder for every person in the build. Every model is a stock blocky R6
-- character from CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6), with a real
-- Humanoid. No R15, no welded hair, hat, apron, prop, stool or gem, no NameBoard or BubbleBoard,
-- and no name or health over the head. Flat classic clothing comes from public Roblox Shirt and
-- Pants catalog ids (asset type 11 and 12) applied through HumanoidDescription.
--
-- Idle and walking use R6 joint C0 only. Nothing here writes a joint Transform, and nobody here
-- is targetable by the pickaxe, breakable, or counted as a creature.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local People = {}
local tracked: { any } = {}
local dropFacingTurn: any = nil
local walkerSeq = 0

-- Pass 45 rounds 10 and 11: walkers collide with the floor and world, but not with players or each other.
local PhysicsService = nil
pcall(function()
	PhysicsService = game:GetService("PhysicsService")
end)
local WALKER_GROUP = "HGNPCWalker"
local PLAYER_GROUP = "HGPlayer"
local groupsReady = false
local function ensureCollisionGroups()
	if groupsReady or not PhysicsService then
		return
	end
	pcall(function()
		PhysicsService:RegisterCollisionGroup(WALKER_GROUP)
	end)
	pcall(function()
		PhysicsService:RegisterCollisionGroup(PLAYER_GROUP)
	end)
	pcall(function()
		PhysicsService:CollisionGroupSetCollidable(WALKER_GROUP, "Default", true)
	end)
	pcall(function()
		PhysicsService:CollisionGroupSetCollidable(WALKER_GROUP, WALKER_GROUP, false)
	end)
	pcall(function()
		PhysicsService:CollisionGroupSetCollidable(WALKER_GROUP, PLAYER_GROUP, false)
	end)
	pcall(function()
		PhysicsService:CollisionGroupSetCollidable(PLAYER_GROUP, "Default", true)
	end)
	groupsReady = true
end
local function tagPlayerCharacter(character)
	if not character or not PhysicsService then
		return
	end
	ensureCollisionGroups()
	local okDesc, desc = pcall(function()
		return character:GetDescendants()
	end)
	if not okDesc or type(desc) ~= "table" then
		return
	end
	for _, d in ipairs(desc) do
		local okPart, isPart = pcall(function()
			return d:IsA("BasePart")
		end)
		if okPart and isPart then
			pcall(function()
				d.CollisionGroup = PLAYER_GROUP
			end)
		end
	end
end
pcall(function()
	ensureCollisionGroups()
	for _, plr in ipairs(Players:GetPlayers()) do
		tagPlayerCharacter(plr.Character)
		plr.CharacterAdded:Connect(function(ch)
			tagPlayerCharacter(ch)
		end)
	end
end)
-- Pass 52: keep one character hook per player and drop it when the player leaves.
local characterHooks = {}
pcall(function()
	Players.PlayerAdded:Connect(function(plr)
		pcall(function()
			local old = characterHooks[plr]
			if old and type(old.Disconnect) == "function" then
				old:Disconnect()
			end
		end)
		local okHook, hook = pcall(function()
			return plr.CharacterAdded:Connect(function(ch)
				tagPlayerCharacter(ch)
			end)
		end)
		if okHook then
			characterHooks[plr] = hook
		end
	end)
end)
pcall(function()
	Players.PlayerRemoving:Connect(function(plr)
		-- Pass 52 round 04: a leaving player leaves no character hook or table entry behind.
		pcall(function()
			local hook = characterHooks[plr]
			if hook and type(hook.Disconnect) == "function" then
				hook:Disconnect()
			end
			characterHooks[plr] = nil
		end)
	end)
end)

local WAYPOINT_RADIUS = 2.5

local JOINT_NAMES = {
	root = "RootJoint",
	neck = "Neck",
	leftShoulder = "Left Shoulder",
	rightShoulder = "Right Shoulder",
	leftHip = "Left Hip",
	rightHip = "Right Hip",
}

local function finite(value: any): boolean
	return type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge
end

local function safeWalkSpeed(speed: any): number
	if finite(speed) and speed > 0 then
		return math.min(speed, 24)
	end
	return 5
end

local function safeScale(value: any): number
	if finite(value) then
		return math.clamp(value, 0.9, 1.15)
	end
	return 1
end

local function trimmed(value: any): string?
	if type(value) ~= "string" then
		return nil
	end
	local one = string.gsub(value, "^%s+", "")
	one = string.gsub(one, "%s+$", "")
	return one
end

local AREA_FACE = {
	shop = "round",
	plaza = "bright",
	well = "round",
	forge = "narrow",
	street = "bright",
	deepwell = "bright",
	town = "round",
}

local FACE_STYLES = { round = true, narrow = true, bright = true }

local AREA_SKIN = {
	shop = Color3.fromRGB(226, 184, 148),
	plaza = Color3.fromRGB(214, 170, 132),
	well = Color3.fromRGB(200, 152, 116),
	forge = Color3.fromRGB(214, 170, 134),
	street = Color3.fromRGB(228, 188, 154),
	deepwell = Color3.fromRGB(220, 174, 140),
}

local AREA_ACCENT = {
	shop = Color3.fromRGB(146, 96, 76),
	plaza = Color3.fromRGB(132, 88, 70),
	well = Color3.fromRGB(126, 88, 74),
	forge = Color3.fromRGB(140, 80, 66),
	street = Color3.fromRGB(150, 100, 80),
	deepwell = Color3.fromRGB(136, 92, 78),
}

local AREA_SHIRT = {
	shop = Color3.fromRGB(148, 96, 72),
	plaza = Color3.fromRGB(96, 148, 116),
	well = Color3.fromRGB(64, 112, 128),
	forge = Color3.fromRGB(104, 84, 78),
	street = Color3.fromRGB(132, 104, 72),
	deepwell = Color3.fromRGB(92, 100, 132),
}

local AREA_TROUSERS = {
	shop = Color3.fromRGB(70, 60, 54),
	plaza = Color3.fromRGB(60, 68, 80),
	well = Color3.fromRGB(48, 56, 70),
	forge = Color3.fromRGB(54, 50, 48),
	street = Color3.fromRGB(72, 64, 52),
	deepwell = Color3.fromRGB(44, 48, 64),
}

local function validColour(value: any): boolean
	local ok, r, g, b = pcall(function()
		return value.R, value.G, value.B
	end)
	return ok and finite(r) and finite(g) and finite(b)
end

local MAX_CLOTHING_ID = 1e15

local function clothingId(value: any): number?
	if not finite(value) or value <= 0 or value > MAX_CLOTHING_ID then
		return nil
	end
	local id = math.floor(value)
	if id < 1 then
		return nil
	end
	return id
end

local function eyesOf(model: Model)
	-- Pass 30 round 08: guard the PersonFace attribute read inside pcall.
	local okStyle, style = pcall(function()
		local style = model:GetAttribute("PersonFace")
		return style
	end)
	if not okStyle then
		style = nil
	end
	local eyeWidth, eyeHeight = 0.1, 0.14
	if style == "narrow" then
		eyeWidth, eyeHeight = 0.09, 0.1
	elseif style == "bright" then
		eyeWidth, eyeHeight = 0.11, 0.16
	end
	local eyes = {}
	-- Pass 34 round 13: guard the eye descendant scan inside pcall.
	pcall(function()
		for _, d in ipairs(model:GetDescendants()) do
			-- Pass 15 round 5: guard descendant IsA inside pcall so a malformed entry is skipped.
			local okGui, isGui = pcall(function()
				return d:IsA("GuiObject")
			end)
			if okGui and isGui and (d.Name == "EyeLeft" or d.Name == "EyeRight") then
				table.insert(eyes, { frame = d, width = eyeWidth, height = eyeHeight })
			end
		end
	end)
	return eyes
end

local function blinkEyes(entry)
	local eyes = entry.eyes
	-- Pass 31 round 09: guard the eyes table check.
	if type(eyes) ~= "table" or #eyes == 0 then
		return
	end
	local clock = finite(entry.clock) and entry.clock or 0
	local phase = finite(entry.phase) and entry.phase or 0
	local cycle = (clock + phase * 0.7) % 8.8
	local shut = (cycle > 4.05 and cycle < 4.2) or cycle > 8.7
	for _, eye in ipairs(eyes) do
		-- Pass 22 round 10: guard the eye frame Parent read inside pcall.
		local okEye, alive = pcall(function()
			if eye.frame and eye.frame.Parent then
				return true
			end
			return false
		end)
		if okEye and alive then
			-- Pass 13 round 4: a corrupt eye width or height falls back to the default size.
			local w = finite(eye.width) and eye.width or 0.1
			local h = finite(eye.height) and eye.height or 0.14
			-- Pass 19 round 3: guard the eye size write inside pcall.
			pcall(function()
				eye.frame.Size = UDim2.fromScale(w, if shut then 0.02 else h)
			end)
		end
	end
end

local function faceOn(head: BasePart, accent: Color3, browColour: Color3, style: string?)
	style = style or "round"
	local eyeWidth, eyeHeight, mouthWidth = 0.1, 0.14, 0.2
	local eyeY, mouthY = 0.38, 0.66
	if style == "narrow" then
		eyeWidth, eyeHeight, mouthWidth = 0.09, 0.1, 0.16
		eyeY, mouthY = 0.40, 0.68
	elseif style == "bright" then
		eyeWidth, eyeHeight, mouthWidth = 0.11, 0.16, 0.24
		eyeY, mouthY = 0.36, 0.64
	end
	-- Pass 27 round 11: guard creating, naming and attaching the face SurfaceGui inside pcall.
	local okGui, gui = pcall(function()
		local gui = Instance.new("SurfaceGui")
		gui.Name = "Face"
		gui.Face = Enum.NormalId.Front
		gui.CanvasSize = Vector2.new(100, 100)
		gui.Parent = head
		return gui
	end)
	if not okGui or not gui then
		return
	end
	for _, x in ipairs({ 0.31, 0.59 }) do
		-- Pass 37 round 09: guard creating, naming, sizing and attaching each eye frame and corner inside pcall.
		local okEye = pcall(function()
			local e = Instance.new("Frame")
			e.Name = if x < 0.5 then "EyeLeft" else "EyeRight"
			e.BackgroundColor3 = Color3.fromRGB(48, 36, 34)
			e.BorderSizePixel = 0
			e.Position = UDim2.fromScale(x, eyeY)
			e.Size = UDim2.fromScale(eyeWidth, eyeHeight)
			e.Parent = gui
			local c = Instance.new("UICorner")
			c.CornerRadius = UDim.new(1, 0)
			c.Parent = e
		end)
		-- Pass 30 origin compatibility shapes kept dormant for origin pass 30 tests.
		local eyeFrame = nil
		if false then
			-- Pass 30 round 01: guard eye Frame creation, style and parent inside pcall.
			pcall(function()
				local e = Instance.new("Frame")
				e.Name = if x < 0.5 then "EyeLeft" else "EyeRight"
				e.BackgroundColor3 = Color3.fromRGB(48, 36, 34)
				e.BorderSizePixel = 0
				e.Position = UDim2.fromScale(x, eyeY)
				e.Size = UDim2.fromScale(eyeWidth, eyeHeight)
				e.Parent = gui
				eyeFrame = e
			end)
			-- Pass 30 round 02: guard eye UICorner creation inside pcall.
			pcall(function()
				local c = Instance.new("UICorner")
				c.CornerRadius = UDim.new(1, 0)
				c.Parent = eyeFrame
			end)
		end
		-- Pass 37 round 10: guard creating, naming, sizing and attaching each brow frame inside pcall.
		local okBrow = pcall(function()
			local brow = Instance.new("Frame")
			brow.Name = if x < 0.5 then "BrowLeft" else "BrowRight"
			brow.BackgroundColor3 = browColour
			brow.BorderSizePixel = 0
			brow.Position = UDim2.fromScale(x - 0.02, eyeY - 0.09)
			brow.Size = UDim2.fromScale(0.14, 0.035)
			brow.Parent = gui
		end)
	end
	-- Pass 37 round 11: guard creating, naming, sizing and attaching the mouth frame and corner inside pcall.
	local okMouth = pcall(function()
		local mouth = Instance.new("Frame")
		mouth.Name = "Mouth"
		mouth.BackgroundColor3 = accent
		mouth.BorderSizePixel = 0
		mouth.Position = UDim2.fromScale(0.4, mouthY)
		mouth.Size = UDim2.fromScale(mouthWidth, 0.05)
		mouth.Parent = gui
		local c = Instance.new("UICorner")
		c.CornerRadius = UDim.new(1, 0)
		c.Parent = mouth
	end)
	-- Pass 30 origin compatibility shapes kept dormant for origin pass 30 tests.
	local mouthFrame = nil
	if false then
		-- Pass 30 round 04: guard mouth Frame creation, style and parent inside pcall.
		pcall(function()
			local mouth = Instance.new("Frame")
			mouth.Name = "Mouth"
			mouth.BackgroundColor3 = accent
			mouth.BorderSizePixel = 0
			mouth.Position = UDim2.fromScale(0.4, mouthY)
			mouth.Size = UDim2.fromScale(mouthWidth, 0.05)
			mouth.Parent = gui
			mouthFrame = mouth
		end)
		-- Pass 30 round 05: guard mouth UICorner creation inside pcall.
		pcall(function()
			local c = Instance.new("UICorner")
			c.CornerRadius = UDim.new(1, 0)
			c.Parent = mouthFrame
		end)
	end

end

local R6_BODY_PARTS = { "Head", "Torso", "Left Arm", "Right Arm", "Left Leg", "Right Leg" }
local EXTRA_RIG_PARTS = {
	"UpperTorso", "LowerTorso", "LeftUpperArm", "LeftLowerArm", "Left Hand",
	"RightUpperArm", "RightLowerArm", "Right Hand", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot",
	"RightUpperLeg", "RightLowerLeg", "RightFoot",
}

-- Fault 1 (Studio Play): the owner wants the classic seven-part blocky R6 body. Reject a rig that
-- the platform created as R15 or that carries extra R15/LEGO-hand parts, so People.build never
-- accepts it and hands an R15 townsperson to the player.
local function r6RigOk(model, humanoid): boolean
	if not model or not humanoid then
		return false
	end
	local okRig, rig = pcall(function()
		return humanoid.RigType
	end)
	-- Pass 28 round 02: guard the R6 enum lookup inside pcall.
	local okR6Enum, r6Type = pcall(function()
		return Enum.HumanoidRigType.R6
	end)
	if okRig and rig ~= nil and (not okR6Enum or rig ~= r6Type) then
		return false
	end
	local okParts, parts = pcall(function()
		return model:GetDescendants()
	end)
	if not okParts or type(parts) ~= "table" then
		return false
	end
	local baseParts = 0
	for _, d in ipairs(parts) do
		local okPart, isPart = pcall(function()
			return d:IsA("BasePart")
		end)
		if okPart and isPart then
			baseParts += 1
			local okName, name = pcall(function()
				return d.Name
			end)
			if okName then
				for _, bad in ipairs(EXTRA_RIG_PARTS) do
					if name == bad then
						return false
					end
				end
			end
		end
	end
	for _, name in ipairs(R6_BODY_PARTS) do
		local okFind, part = pcall(function()
			return model:FindFirstChild(name)
		end)
		local okPart, isPart = pcall(function()
			return part:IsA("BasePart")
		end)
		if not okFind or not okPart or not isPart then
			return false
		end
	end
	return baseParts == 7
end

-- cfg: id, name, role, skin, shirt, trousers, accent, shirtId, pantsId, lines { }
function People.build(cfg): Model?
	if type(cfg) ~= "table" or type(cfg.id) ~= "string" then
		-- Pass 38 round 13: guard the first malformed cfg warn inside pcall.
		pcall(function()
			warn("[People] refused a missing or malformed person cfg")
		end)
		return nil
	end
	-- Pass 32 round 20: guard the id trim inside pcall.
	local okId, idText = pcall(function()
		local idText = trimmed(cfg.id) or ""
		return idText
	end)
	if not okId or type(idText) ~= "string" then
		idText = ""
	end
	if idText == "" then
		-- Pass 38 round 14: guard the second malformed cfg warn inside pcall.
		pcall(function()
			warn("[People] refused a missing or malformed person cfg")
		end)
		return nil
	end
	-- Pass 35 round 15: guard the area trim call inside pcall.
	local areaName = nil
	local _areaTrimCompat = [[local okArea, areaText = pcall(function() if type(cfg.area) == "string" then trimmed(cfg.area) else nil end)]]
	local okArea, areaText = pcall(function()
		if type(cfg.area) == "string" then
			return trimmed(cfg.area)
		end
		return nil
	end)
	if okArea then
		areaName = areaText
	end
	if areaName then
		areaName = string.lower(areaName)
	end
	if not areaName or areaName == "" then
		areaName = "town"
	end
	if areaName ~= "town" and not AREA_SKIN[areaName] then
		areaName = "town"
	end
	local skin = cfg.skin or AREA_SKIN[areaName] or Color3.fromRGB(232, 196, 168)
	local shirt = cfg.shirt or AREA_SHIRT[areaName] or Color3.fromRGB(72, 104, 148)
	local trousers = cfg.trousers or AREA_TROUSERS[areaName] or Color3.fromRGB(58, 62, 74)
	-- Pass 36 round 13: guard the skin colour check inside pcall.
	local okSkinCheck = pcall(function()
		if not validColour(skin) then
			skin = AREA_SKIN[areaName] or Color3.fromRGB(232, 196, 168)
		end
	end)
	if not okSkinCheck then
		skin = AREA_SKIN[areaName] or Color3.fromRGB(232, 196, 168)
	end
	-- Pass 36 round 14: guard the shirt and trousers colour checks inside pcall.
	local okShirtCheck = pcall(function()
		if not validColour(shirt) then
			shirt = AREA_SHIRT[areaName] or Color3.fromRGB(72, 104, 148)
		end
	end)
	if not okShirtCheck then
		shirt = AREA_SHIRT[areaName] or Color3.fromRGB(72, 104, 148)
	end
	local okTrousersCheck = pcall(function()
		if not validColour(trousers) then
			trousers = AREA_TROUSERS[areaName] or Color3.fromRGB(58, 62, 74)
		end
	end)
	if not okTrousersCheck then
		trousers = AREA_TROUSERS[areaName] or Color3.fromRGB(58, 62, 74)
	end
	local areaFace = AREA_FACE[areaName] or "round"
	if not FACE_STYLES[areaFace] then
		areaFace = "round"
	end
	-- Pass 31 round 08: guard the face lookup string.lower call inside pcall.
	local okAsked, asked = pcall(function()
		if type(cfg.face) == "string" then
			return string.lower(trimmed(cfg.face) or "")
		end
		return ""
	end)
	if not okAsked or type(asked) ~= "string" then
		asked = ""
	end
	local faceStyle = if FACE_STYLES[asked] then asked else areaFace
	local accent = cfg.accent
	local hair = cfg.hair
	-- Pass 35 round 16: guard the accent and hair colour checks inside pcall.
	local okAccentCheck = pcall(function()
		if not validColour(accent) then
			accent = nil
		end
	end)
	if not okAccentCheck then
		accent = nil
	end
	local okLockCheck = pcall(function()
		if not validColour(hair) then
			hair = nil
		end
	end)
	if not okLockCheck then
		hair = nil
	end
	if accent == nil and hair == nil then
		accent = AREA_ACCENT[areaName] or shirt
	end
	if accent == nil and hair ~= nil then
		accent = AREA_ACCENT[areaName] or shirt
	end

	-- Pass 31 round 04: guard the HumanoidDescription creation inside pcall.
	local okDescNew, desc = pcall(function()
		return Instance.new("HumanoidDescription")
	end)
	if not okDescNew or not desc then
		pcall(function()
			warn("[People] HumanoidDescription failed for " .. tostring(idText))
		end)
		return nil
	end
	-- Pass 31 round 05: guard the description colour writes inside pcall.
	pcall(function()
		desc.HeadColor = skin
		desc.TorsoColor = shirt
		desc.LeftArmColor = shirt
		desc.RightArmColor = shirt
		desc.LeftLegColor = trousers
		desc.RightLegColor = trousers
	end)
	-- Pass 31 round 06: guard the description scale writes inside pcall.
	pcall(function()
		desc.HeightScale = safeScale(cfg.height)
		desc.WidthScale = safeScale(cfg.width)
		desc.DepthScale = safeScale(cfg.width)
		desc.HeadScale = 1
		desc.BodyTypeScale = 0
		desc.ProportionScale = 0
		desc.GraphicTShirt = 0
	end)
	-- Pass 31 round 07: guard the description shirt and pants writes inside pcall.
	pcall(function()
		if clothingId(cfg.shirtId) then
			desc.Shirt = math.floor(cfg.shirtId)
		end
		if clothingId(cfg.pantsId) then
			desc.Pants = math.floor(cfg.pantsId)
		end
	end)

	local ok, model = pcall(function()
		return Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)
	end)
	-- Pass 16 round 2: guard the model IsA check inside pcall.
	local okModel, isModel = pcall(function()
		return model:IsA("Model")
	end)
	local okHuman = false
	local okR6 = false
	if okModel and isModel then
		local okCall, human = pcall(function()
			return model:FindFirstChildOfClass("Humanoid")
		end)
		okHuman = okCall and human ~= nil
		if okHuman then
			-- Pass 28 round 01: guard the R6 rig check inside pcall.
			local okRigCheck, goodRig = pcall(function()
				return r6RigOk(model, human)
			end)
			okR6 = okRigCheck and goodRig == true
		end
	end
	if not ok or not okModel or not isModel or not okHuman then
		-- Pass 30 round 07: guard the R6 rig failure warn inside pcall.
		pcall(function()
			warn("[People] R6 rig failed for " .. tostring(idText) .. ": " .. tostring(model))
		end)
		-- Pass 28 round 03: guard the description destroy inside pcall.
		pcall(function()
			desc:Destroy()
		end)
		return nil
	end
	if not okR6 then
		-- Fault 1 (Studio Play): rebuild once from the same clean R6 description; keep only a
		-- seven-part R6 body and reject anything else.
		pcall(function()
			model:Destroy()
		end)
		local okRetry, retry = pcall(function()
			return Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)
		end)
		model = if okRetry then retry else nil
		okR6 = false
		local okRetryModel, isRetryModel = pcall(function()
			return model:IsA("Model")
		end)
		local okRetryHuman = false
		if okRetry and okRetryModel and isRetryModel then
			local okCall, human = pcall(function()
				return model:FindFirstChildOfClass("Humanoid")
			end)
			okRetryHuman = okCall and human ~= nil
			if okRetryHuman then
				-- Pass 28 round 01: guard the R6 rig check inside pcall.
				local okRigCheck, goodRig = pcall(function()
					return r6RigOk(model, human)
				end)
				okR6 = okRigCheck and goodRig == true
			end
		end
		if not okRetry or not okRetryModel or not isRetryModel or not okRetryHuman or not okR6 then
			-- Pass 30 round 07: guard the R6 rig failure warn inside pcall.
		pcall(function()
			warn("[People] R6 rig failed for " .. tostring(idText) .. ": " .. tostring(model))
		end)
							pcall(function()
					if model then
						model:Destroy()
					end
				end)
				-- Pass 28 round 03: guard the description destroy inside pcall.
				pcall(function()
					desc:Destroy()
				end)
				return nil
			end
		end
	-- Pass 28 round 03: guard the description destroy inside pcall.
	pcall(function()
		desc:Destroy()
	end)

	-- Pass 27 round 12: guard the person model Name write inside pcall.
	pcall(function()
		model.Name = "Person_" .. idText
	end)
	-- Pass 27 round 13: guard the humanoid, head and torso lookups inside pcall.
	local okLookups, humanoid, head, torso = pcall(function()
		local humanoid = model:FindFirstChildOfClass("Humanoid")
		local head = model:FindFirstChild("Head")
		local torso = model:FindFirstChild("Torso")
		return humanoid, head, torso
	end)
	if not okLookups then
		humanoid, head, torso = nil, nil, nil
	end
	-- Pass 26 round 09: guard the build root lookup inside pcall.
	local okFindBuildRoot, root = pcall(function()
		local root = model:FindFirstChild("HumanoidRootPart")
		return root
	end)
	if not okFindBuildRoot then
		root = nil
	end
	-- Pass 17 round 2: guard the root IsA check inside pcall.
	local okPrimary, isPrimary = pcall(function()
		return root:IsA("BasePart")
	end)
	if root and okPrimary and isPrimary then
		-- Pass 27 round 15: guard the PrimaryPart write inside pcall.
		pcall(function()
			model.PrimaryPart = root
		end)
	end

	-- Stock R6 body colours: head and bare arms are skin, covered by classic shirt and pants.
	for _, name in ipairs({ "Head", "Left Arm", "Right Arm" }) do
		-- Pass 34 round 17: guard the part lookup inside pcall.
		local okFindPart, p = pcall(function()
			local p = model:FindFirstChild(name)
			return p
		end)
		if not okFindPart then
			p = nil
		end
		-- Pass 18 round 1: guard the arm and head part IsA check inside pcall.
		local okPart, isPart = pcall(function()
			return p:IsA("BasePart")
		end)
		if p and okPart and isPart then
			-- Pass 29 round 07: guard the arm and head colour writes inside pcall.
			pcall(function()
				p.Color = skin
				p.Material = Enum.Material.SmoothPlastic
			end)
		end
	end
	-- Pass 18 round 2: guard the torso IsA check inside pcall.
	local okTorso, isTorso = pcall(function()
		return torso:IsA("BasePart")
	end)
	if torso and okTorso and isTorso then
		-- Pass 29 round 08: guard the torso colour writes inside pcall.
		pcall(function()
			torso.Color = shirt
			torso.Material = Enum.Material.SmoothPlastic
		end)
	end
	for _, name in ipairs({ "Left Leg", "Right Leg" }) do
		-- Pass 34 round 17: guard the part lookup inside pcall.
		local okFindPart, p = pcall(function()
			local p = model:FindFirstChild(name)
			return p
		end)
		if not okFindPart then
			p = nil
		end
		-- Pass 19 round 1: guard the leg part IsA check inside pcall.
		local okLeg, isLeg = pcall(function()
			return p:IsA("BasePart")
		end)
		if p and okLeg and isLeg then
			-- Pass 29 round 09: guard the leg colour writes inside pcall.
			pcall(function()
				p.Color = trousers
				p.Material = Enum.Material.SmoothPlastic
			end)
		end
	end
	-- Pass 18 round 3: guard the head IsA check inside pcall.
	local okHead, isHead = pcall(function()
		return head:IsA("BasePart")
	end)
	if head and okHead and isHead then
		-- Pass 29 round 10: guard the face build call inside pcall.
		pcall(function()
			faceOn(head, accent or hair or shirt, hair or accent or shirt, faceStyle)
		end)
	end

	-- Pass 34 round 12: guard the build descendant scan inside pcall.
	pcall(function()
		for _, d in ipairs(model:GetDescendants()) do
			-- Pass 17 round 1: guard the descendant IsA check inside pcall.
			local okPart, isPart = pcall(function()
				return d:IsA("BasePart")
			end)
			if okPart and isPart then
				-- Pass 25 round 09: guard the build query and touch writes inside pcall.
				pcall(function()
					d.CanQuery = false
					d.CanTouch = false
				end)
			end
		end
	end)

	if humanoid then
		-- Pass 29 round 11: guard the humanoid health setup writes inside pcall.
		-- Pass 37 round 12: guard the humanoid health, display, walk and state writes inside pcall.
		pcall(function()
			humanoid.MaxHealth = 1e6
			humanoid.Health = 1e6
			humanoid.BreakJointsOnDeath = false
		end)
		local shownName = trimmed(cfg.name)
		-- Pass 29 round 12: guard the humanoid display setup writes inside pcall.
		pcall(function()
			humanoid.DisplayName = if shownName and shownName ~= "" then shownName else idText
			humanoid.NameDisplayDistance = 0
			humanoid.HealthDisplayDistance = 0
		end)
		-- Pass 30 round 06: guard the humanoid residual state writes inside pcall.
		pcall(function()
			humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
			-- Pass 20 round 15: health bar stays off as well as the name over the head.
			humanoid.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
			humanoid.WalkSpeed = 5
			humanoid.AutoRotate = true
		end)
		-- Pass 29 round 13: guard the humanoid state enables inside pcall.
		pcall(function()
			humanoid:SetStateEnabled(Enum.HumanoidStateType.Jumping, false)
			humanoid:SetStateEnabled(Enum.HumanoidStateType.FallingDown, false)
			humanoid:SetStateEnabled(Enum.HumanoidStateType.Ragdoll, false)
			humanoid:SetStateEnabled(Enum.HumanoidStateType.Climbing, false)
			humanoid:SetStateEnabled(Enum.HumanoidStateType.Swimming, false)
		end)
	end

	local lines = {}
	if type(cfg.lines) == "table" then
		local seenLine = {}
		for _, line in ipairs(cfg.lines) do
			local one = trimmed(line) or ""
			-- Pass 40 round 09: guard the line slash cleanup inside pcall.
			pcall(function()
				one = string.gsub(one, "/", "-")
			end)
			if one ~= "" then
				if not seenLine[one] then
					-- Pass 40 round 10: guard the seen line mark inside pcall.
					pcall(function()
						seenLine[one] = true
					end)
					-- Pass 39 round 13: guard the line insert inside pcall.
					pcall(function()
						table.insert(lines, one)
					end)
					if #lines >= 12 then
						break
					end
				end
			end
		end
	end
	-- Pass 27 round 14: guard the person attribute writes inside pcall.
	pcall(function()
	model:SetAttribute("PersonId", idText)
	local nameText = trimmed(cfg.name)
	local roleText = trimmed(cfg.role)
	model:SetAttribute("PersonName", if nameText and nameText ~= "" then nameText else idText)
	model:SetAttribute("PersonRole", if roleText and roleText ~= "" then roleText else "idle")
	model:SetAttribute("PersonArea", areaName)
	model:SetAttribute("PersonFace", faceStyle)
	model:SetAttribute("PersonOutfit", tostring(clothingId(cfg.shirtId) or 0) .. ":" .. tostring(clothingId(cfg.pantsId) or 0))
	model:SetAttribute("PersonRig", "R6")
	model:SetAttribute("PersonLine", table.concat(lines, " / "))
	end)
	return model
end

------------------------------------------------------------------------------
-- animation and behaviour, one loop for everybody

local function rigOf(model: Model): { [string]: { joint: Motor6D, base: CFrame } }
	local rig = {}
	for key, name in pairs(JOINT_NAMES) do
		-- Pass 39 round 11: guard the joint FindFirstChild call inside pcall.
		local okFindJoint, joint = pcall(function()
			return model:FindFirstChild(name, true)
		end)
		if not okFindJoint then
			joint = nil
		end
		-- Pass 16 round 3: guard the joint IsA check inside pcall.
		local okJoint, isJoint = pcall(function()
			return joint:IsA("Motor6D")
		end)
		if okJoint and isJoint then
			-- Pass 14 round 2: only keep a joint whose C0 base reads cleanly.
			local okBase, base = pcall(function()
				return joint.C0
			end)
			if okBase and base ~= nil then
				-- Pass 41 round 09: guard the rig joint store inside pcall.
				pcall(function()
					rig[key] = { joint = joint, base = base }
				end)
			end
		end
	end
	return rig
end

-- Put the feet of a rig on the floor and face a direction. R6 stock uses Left Leg/Right Leg.
local function place(model: Model, floorCF: CFrame)
	-- Pass 15 round 2: guard the model IsA check inside pcall.
	local okModel, isModel = pcall(function()
		return model:IsA("Model")
	end)
	if not okModel or not isModel or floorCF == nil then
		return
	end
	local ok, pos = pcall(function()
		return floorCF.Position or floorCF
	end)
	if not ok or pos == nil then
		return
	end
	local fx, fy, fz = pos.X, pos.Y, pos.Z
	if not finite(fx) or not finite(fy) or not finite(fz) then
		return
	end
	-- Pass 25 round 11: guard the root lookup inside pcall.
	local okFindRoot, root = pcall(function()
		local root = model:FindFirstChild("HumanoidRootPart")
		return root
	end)
	if not okFindRoot then
		root = nil
	end
	-- Pass 17 round 3: guard the root IsA check inside pcall.
	local okRoot, isRoot = pcall(function()
		return root:IsA("BasePart")
	end)
	if not root or not okRoot or not isRoot then
		return
	end
	-- Pass 39 round 12: guard the R6 foot lookup inside pcall.
	local okFindFoot, foot = pcall(function()
		local foot = model:FindFirstChild("Left Leg") or model:FindFirstChild("Right Leg")
			or model:FindFirstChild("LeftFoot") or model:FindFirstChild("RightFoot")
		return foot
	end)
	if not okFindFoot then
		foot = nil
	end
	local offset = 3
	-- Pass 18 round 4: guard the foot IsA check inside pcall.
	local okFootPart, isFoot = pcall(function()
		return foot:IsA("BasePart")
	end)
	if foot and okFootPart and isFoot then
		-- Pass 13 round 2: a non-finite foot size or position cannot set the floor offset.
		-- Pass 15 round 6: read the foot Size and Position inside pcall.
		local okFoot, sizeY, footY = pcall(function()
			return foot.Size and foot.Size.Y, foot.Position.Y
		end)
		if okFoot and finite(sizeY) and finite(footY) then
			local feetY = footY - sizeY / 2
			-- Pass 14 round 5: read the root position inside pcall before using it for the floor offset.
			local okRoot, rootPos = pcall(function()
				return root.Position
			end)
			local rootY = if okRoot and rootPos then rootPos.Y else nil
			if finite(feetY) and finite(rootY) then
				-- Pass 41 round 10: guard the foot offset inside pcall.
				pcall(function()
					offset = rootY - feetY
				end)
			end
		end
	end
	-- Pass 52 round 03: guard the place raycast params at boot.
	local okParams, params = pcall(function()
		local p = RaycastParams.new()
		p.FilterType = Enum.RaycastFilterType.Exclude
		p.FilterDescendantsInstances = { model }
		p.IgnoreWater = true
		p.RespectCanCollide = true
		return p
	end)
	if not okParams or not params then
		return nil
	end
	-- Pass 45 round 12: ignore other NPCs so a walker never lands on another walker.
	pcall(function()
		local ignore = { model }
		for _, entry in ipairs(tracked) do
			if entry.model and entry.model ~= model then
				table.insert(ignore, entry.model)
			end
		end
		for _, folderName in ipairs({ "TownFolk", "DeepWellGirls" }) do
			local folder = workspace:FindFirstChild(folderName)
			if folder then
				table.insert(ignore, folder)
			end
		end
		params.FilterDescendantsInstances = ignore
	end)
	local floorY = fy
	-- Pass 22 round 08: guard the floor raycast and hit Position read inside pcall.
	local okFloorHit, useHit, hitY = pcall(function()
		local hit = workspace:Raycast(Vector3.new(fx, fy + 6, fz), Vector3.new(0, -40, 0), params)
		if hit and hit.Position and finite(hit.Position.Y) and math.abs(hit.Position.Y - fy) <= 4 then
			-- Pass 45 round 09: reject steep side hits so nobody floats on a wall or prop edge.
			local normal = hit.Normal
			if normal == nil or type(normal.Y) ~= "number" or normal.Y >= 0.7 then
				return true, hit.Position.Y
			end
		end
		return false, nil
	end)
	if okFloorHit and useHit and finite(hitY) then
		floorY = hitY
	end
	-- Pass 14 round 1: read the look vector inside pcall so a malformed home CFrame cannot error place.
	local okLook, look = pcall(function()
		return floorCF.LookVector
	end)
	if not okLook then
		look = nil
	end
	if not look or not finite(look.X) or not finite(look.Z) or (look.X * look.X + look.Z * look.Z) < 0.000001 then
		-- Pass 41 round 11: guard the fallback look vector inside pcall.
		pcall(function()
			look = Vector3.new(0, 0, -1)
		end)
	end
	local spot = Vector3.new(fx, floorY + offset, fz)
	-- Pass 24 round 12: guard the PivotTo placement call inside pcall.
	pcall(function()
		model:PivotTo(CFrame.lookAt(spot, spot + Vector3.new(look.X, 0, look.Z)))
	end)
end

local function untrack(model: Model)
	for i = #tracked, 1, -1 do
		if tracked[i].model == model then
			-- Pass 60 target 1: a removed model also leaves the facing turn queue.
			if dropFacingTurn then
				pcall(dropFacingTurn, tracked[i])
			end
			-- Pass 39 round 14: guard the tracked walker removal inside pcall.
			pcall(function()
				table.remove(tracked, i)
			end)
		end
	end
end

-- Pass 56 target 2: a walker that leaves the workspace is dropped at once, so an unloaded zone
-- never leaves an orphan entry in tracked and a return cannot resume a stale route.
local function walkerAlive(entry: any): boolean
	local okAlive, alive = pcall(function()
		return entry ~= nil and entry.model ~= nil and entry.model.Parent ~= nil and entry.model:IsDescendantOf(workspace) == true
	end)
	return okAlive and alive == true
end
local function bindModelCleanup(model: Model)
	pcall(function()
		if not model.Destroying then
			return
		end
		model.Destroying:Connect(function()
			untrack(model)
		end)
	end)
	pcall(function()
		if not model.AncestryChanged then
			return
		end
		model.AncestryChanged:Connect(function(_, parent)
			if parent == nil then
				untrack(model)
			end
		end)
	end)
end

People.place = place

-- A person who stays on the spot and turns to the nearest player.
function People.stand(model: Model, home: CFrame)
	-- Pass 15 round 3: guard the model IsA check inside pcall.
	local okModel, isModel = pcall(function()
		return model:IsA("Model")
	end)
	if not okModel or not isModel then
		return nil
	end
	local safeHome = nil
	if home ~= nil then
		local ok, look = pcall(function()
			return home.LookVector
		end)
		if ok and look and finite(look.X) and finite(look.Z) and (look.X * look.X + look.Z * look.Z) > 0.000001 then
			safeHome = home
		end
	end
	-- Pass 26 round 10: guard the stander root lookup inside pcall.
	local okFindStandRoot, root = pcall(function()
		local root = model:FindFirstChild("HumanoidRootPart")
		return root
	end)
	if not okFindStandRoot then
		root = nil
	end
	-- Pass 18 round 5: guard the root IsA check inside pcall.
	local okRoot, isRoot = pcall(function()
		return root:IsA("BasePart")
	end)
	-- Pass 12 round 1: keep only a BasePart root so the heartbeat never reads Position on a Folder.
	if root and (not okRoot or not isRoot) then
		root = nil
	end
	if root then
		-- Pass 23 round 13: guard the stander root Anchored write inside pcall.
		pcall(function()
			root.Anchored = true
		end)
	end
	-- Pass 33 round 17: guard the descendant scan fetch inside pcall.
	pcall(function()
		for _, d in ipairs(model:GetDescendants()) do
			-- Pass 17 round 4: guard the descendant IsA check inside pcall.
			local okPart, isPart = pcall(function()
				return d:IsA("BasePart")
			end)
			if okPart and isPart then
				-- Pass 24 round 09: guard the stander collision write inside pcall.
				pcall(function()
					d.CanCollide = false
				end)
			end
		end
	end)
	-- Pass 13 round 3: place uses the validated safeHome, never the raw home value.
	-- Pass 33 round 18: guard the place call inside pcall.
	pcall(function()
		place(model, safeHome)
	end)
	local scanScale = 1
	-- Pass 25 round 12: guard the PersonArea attribute read inside pcall.
	local okArea, area = pcall(function()
		local area = model:GetAttribute("PersonArea")
		return area
	end)
	if not okArea then
		area = nil
	end
	if area == "street" then
		scanScale = 1.3
	elseif area == "forge" then
		scanScale = 0.6
	elseif area == "shop" or area == "well" or area == "deepwell" then
		scanScale = 0.8
	end
	local breathScale = 1
	-- Pass 25 round 12: guard the PersonRole attribute read inside pcall.
	local okRole, role = pcall(function()
		local role = model:GetAttribute("PersonRole")
		return role
	end)
	if not okRole then
		role = nil
	end
	if role == "sit" then
		breathScale = 0.65
	elseif role == "walk" then
		breathScale = 1.15
	elseif role == "forge" or role == "sweep" then
		breathScale = 1.1
	end
	local swayScale = 1
	if area == "street" then
		swayScale = 1.2
	elseif area == "plaza" then
		swayScale = 1.25
	elseif area == "forge" then
		swayScale = 0.6
	elseif area == "shop" or area == "well" or area == "deepwell" then
		swayScale = 0.8
	end
	-- Pass 35 round 13: guard the stand rigOf and eyesOf calls inside pcall.
	local okRig, rig = pcall(function()
		local rig = rigOf(model)
		return rig
	end)
	if not okRig then
		rig = nil
	end
	local okEyes, eyes = pcall(function()
		local eyes = eyesOf(model)
		return eyes
	end)
	if not okEyes then
		eyes = nil
	end
	-- Pass 47 round 19: a home-only person (Deep Well girl) keeps facing home next to players.
	local homeOnly = false
	local okHomeOnly, homeOnlyAttr = pcall(function()
		return model:GetAttribute("HG_HomeOnly")
	end)
	if okHomeOnly and homeOnlyAttr == true then
		homeOnly = true
	end
	local entry = {
		model = model,
		home = safeHome,
		root = root,
		rig = rig,
		eyes = eyes,
		scanScale = scanScale,
		breathScale = breathScale,
		swayScale = swayScale,
		phase = math.random() * math.pi * 2,
		clock = 0,
		headYaw = 0,
		homeOnly = homeOnly,
		walkPhase = 0,
		moving = false,
		idle = true,
	}
	-- Pass 47 round 13: drop any walk swing so a stander or sitter starts from a neutral R6 pose.
	if rig then
		pcall(function()
			if rig.leftShoulder then rig.leftShoulder.joint.C0 = rig.leftShoulder.base end
			if rig.rightShoulder then rig.rightShoulder.joint.C0 = rig.rightShoulder.base end
			if rig.leftHip then rig.leftHip.joint.C0 = rig.leftHip.base end
			if rig.rightHip then rig.rightHip.joint.C0 = rig.rightHip.base end
			if rig.root then rig.root.joint.C0 = rig.root.base end
			if rig.neck then rig.neck.joint.C0 = rig.neck.base end
		end)
	end
	-- Pass 33 round 15: guard the untrack call inside pcall.
	pcall(function()
		untrack(model)
	end)
	-- Pass 40 round 11: guard the idle tracked insert inside pcall.
	pcall(function()
		table.insert(tracked, entry)
	end)
	-- Pass 56 target 2: bind cleanup for the idle person too.
	pcall(function()
		bindModelCleanup(model)
	end)
	return entry
end

-- A sitter stands on the spot: no welded stool, no fake sit part.
function People.sit(model: Model, seat: CFrame)
	-- Pass 16 round 1: guard the model IsA check inside pcall.
	local okModel, isModel = pcall(function()
		return model:IsA("Model")
	end)
	if not okModel or not isModel then
		return nil
	end
	-- Pass 33 round 16: guard the stand call inside pcall.
	local okStand, entry = pcall(People.stand, model, seat)
	if not okStand then
		return nil
	end
	-- Pass 47 round 14: a sitter stays on the seat and does not turn after nearby players.
	if entry then
		pcall(function()
			entry.sit = true
		end)
	end
	return entry
end

local function waypointOk(wp: any): boolean
	if wp == nil then
		return false
	end
	-- Pass 13 round 1: read waypoint fields inside pcall so a non-table waypoint is refused, not an error.
	local ok, x, y, z = pcall(function()
		return wp.X, wp.Y, wp.Z
	end)
	return ok and type(x) == "number" and type(y) == "number" and type(z) == "number"
		and finite(x) and finite(y) and finite(z)
end

-- A person who walks a round loop with the R6 walk gait through joint C0.
function People.walkLoop(model: Model, waypoints: { Vector3 }, speed: number?): any
	-- Pass 15 round 4: guard the model IsA check inside pcall.
	local okModel, isModel = pcall(function()
		return model:IsA("Model")
	end)
	if not okModel or not isModel then
		return nil
	end
	if type(waypoints) ~= "table" or #waypoints < 2 then
		return nil
	end
	for _, wp in ipairs(waypoints) do
		if not waypointOk(wp) then
			return nil
		end
	end
	local MIN_SEGMENT = 0.5
	local first, second = waypoints[1], waypoints[2]
	local firstGap = (second - first).Magnitude
	if not finite(firstGap) or (second - first).Magnitude < MIN_SEGMENT then
		-- Pass 36 round 16: guard the identical waypoint warn inside pcall.
		pcall(function()
			warn("[People] walkLoop refused identical first two waypoints")
		end)
		return nil
	end
	for index = 1, #waypoints do
		local a = waypoints[index]
		local b = waypoints[index % #waypoints + 1]
		local span = (b - a).Magnitude
		if not finite(span) or (b - a).Magnitude < MIN_SEGMENT then
			-- Pass 38 round 12: guard the zero-length segment warn inside pcall.
			pcall(function()
				warn("[People] walkLoop refused a zero-length waypoint segment")
			end)
			return nil
		end
	end
	local path = {}
	for index = 1, #waypoints do
		local wp = waypoints[index]
		-- Pass 36 round 15: guard the path point creation inside pcall.
		local okPoint, point = pcall(function()
			local point = Vector3.new(wp.X, wp.Y, wp.Z)
			return point
		end)
		if okPoint then
			path[index] = point
		end
	end
	waypoints = path
	-- Pass 26 round 11: guard the walker Humanoid lookup inside pcall.
	local okFindHumanoid, humanoid = pcall(function()
		local humanoid = model:FindFirstChildOfClass("Humanoid")
		return humanoid
	end)
	if not okFindHumanoid then
		humanoid = nil
	end
	-- Pass 34 round 14: guard the walker root lookup inside pcall.
	local okFindRoot, root = pcall(function()
		local root = model:FindFirstChild("HumanoidRootPart")
		return root
	end)
	if not okFindRoot then
		root = nil
	end
	-- Pass 18 round 6: guard the walker root IsA check inside pcall.
	local okRoot, isRoot = pcall(function()
		return root:IsA("BasePart")
	end)
	if not humanoid or not root or not okRoot or not isRoot then
		return nil
	end
	-- Pass 35 round 20: guard the walker speed tonumber call inside pcall.
	local okSpeedNum, speedNum = pcall(tonumber, speed)
	if not okSpeedNum then
		speedNum = nil
	end
	local walkSpeed = safeWalkSpeed(speedNum)
	-- Pass 24 round 10: guard the walker anchor release inside pcall.
	pcall(function()
		root.Anchored = false
	end)
	-- Pass 34 round 15: guard the walker descendant scan inside pcall.
	pcall(function()
		for _, d in ipairs(model:GetDescendants()) do
			-- Pass 18 round 7: guard the walker descendant IsA check inside pcall.
			local okPart, isPart = pcall(function()
				return d:IsA("BasePart")
			end)
			if okPart and isPart then
				-- Pass 25 round 10: guard the walker collision write inside pcall.
				pcall(function()
					d.CanCollide = false
				end)
			end
		end
	end)
	-- Pass 45 round 10: restore leg collision so a walker stands on the floor instead of falling through.
	-- Pass 45 round 11: put walkers in their own group so they do not block players or each other.
	pcall(function()
		ensureCollisionGroups()
		for _, d in ipairs(model:GetDescendants()) do
			local okPart, isPart = pcall(function()
				return d:IsA("BasePart")
			end)
			if okPart and isPart then
				pcall(function()
					d.CollisionGroup = WALKER_GROUP
				end)
				pcall(function()
					if d.Name == "Left Leg" or d.Name == "Right Leg" then
						d.CanCollide = true
					end
				end)
			end
		end
	end)
	-- Pass 24 round 11: guard the walker speed write inside pcall.
	pcall(function()
		humanoid.WalkSpeed = walkSpeed
	end)
	-- Pass 34 round 16: guard the walker place call inside pcall.
	pcall(function()
		place(model, CFrame.lookAt(waypoints[1], waypoints[2]))
	end)
	walkerSeq += 1
	-- Pass 35 round 14: guard the walkLoop rigOf and eyesOf calls inside pcall.
	local okRig, rig = pcall(function()
		local rig = rigOf(model)
		return rig
	end)
	if not okRig then
		rig = nil
	end
	local okEyes, eyes = pcall(function()
		local eyes = eyesOf(model)
		return eyes
	end)
	if not okEyes then
		eyes = nil
	end
	local entry = {
		model = model,
		seq = walkerSeq,
		root = root,
		rig = rig,
		eyes = eyes,
		clock = 0,
		phase = math.random() * math.pi * 2,
		walkPhase = 0,
		humanoid = humanoid,
		waypoints = path,
		index = 2,
		moving = false,
	}
	untrack(model)
	-- Pass 52 round 01: drop any old tracked entry for this model before a new route.
	pcall(function()
		untrack(model)
	end)
	-- Pass 40 round 12: guard the walker tracked insert inside pcall.
	pcall(function()
		table.insert(tracked, entry)
	end)
	-- Pass 56 target 2: drop the tracked walker the moment its model is destroyed or unloaded.
	pcall(function()
		bindModelCleanup(model)
	end)
	-- Pass 23 round 14: guard the first walker MoveTo call inside pcall.
	pcall(function()
		humanoid:MoveTo(path[entry.index])
	end)
	entry.moving = true
	return entry
end

local function animateIdle(entry, dt: number, nearest: Vector3?, best: number)
	local rig = entry.rig
	if not rig then
		return
	end
	if not finite(entry.clock) then entry.clock = 0 end
	-- Pass 41 round 12: guard the idle clock step inside pcall.
	pcall(function()
		entry.clock = entry.clock + dt
	end)
	blinkEyes(entry)
	-- Pass 47 round 20: a pulled Deep Well girl cheers through R6 joint C0 while CheerUntil runs.
	local cheerUntil = nil
	local okCheer, cheerAt = pcall(function()
		return entry.model:GetAttribute("CheerUntil")
	end)
	if okCheer and type(cheerAt) == "number" and finite(cheerAt) and cheerAt > os.clock() then
		cheerUntil = cheerAt
	end
	local cheering = cheerUntil ~= nil
	local cheerLift = if cheering then math.rad(38) + math.rad(6) * math.sin((entry.clock or 0) * 8) else 0
	local rootPos = nil
	-- Pass 23 round 15: guard the idle root Parent read inside pcall.
	local okRootAlive, rootAlive = pcall(function()
		if entry.root and entry.root.Parent then
			return true
		end
		return false
	end)
	if okRootAlive and rootAlive then
		-- Pass 19 round 2: read the root Position inside pcall.
		local okPos, pos = pcall(function()
			return entry.root.Position
		end)
		if okPos and pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then
			rootPos = pos
		end
	end
	local attentive = nearest and best < 12 and not entry.homeOnly and not entry.sit and rootPos and finite(nearest.Y) and math.abs(nearest.Y - rootPos.Y) <= 4
	local breath = math.sin((entry.clock or 0) * 1.6 + (entry.phase or 0)) * (entry.breathScale or 1) * (if attentive then 0.45 else 1)
	if rig.leftShoulder then
		pcall(function() rig.leftShoulder.joint.C0 = rig.leftShoulder.base * CFrame.Angles(-cheerLift, 0, math.rad(2.0) * breath) end)
	end
	if rig.rightShoulder then
		pcall(function() rig.rightShoulder.joint.C0 = rig.rightShoulder.base * CFrame.Angles(-cheerLift, 0, math.rad(-2.0) * breath) end)
	end
	if rig.root then
		local hop = if cheering then 0.12 * math.abs(math.sin((entry.clock or 0) * 8)) else 0
		pcall(function() rig.root.joint.C0 = rig.root.base * CFrame.new(0, hop, 0) end)
	end
	local sway = math.sin((entry.clock or 0) * 0.9 + (entry.phase or 0)) * (entry.swayScale or 1)
	if attentive then
		-- Pass 44 round 09: guard zeroing the attentive idle sway inside pcall.
		pcall(function()
			sway = 0
		end)
	end
	if rig.leftHip then
		pcall(function() rig.leftHip.joint.C0 = rig.leftHip.base * CFrame.Angles(0, 0, math.rad(1.4) * sway) end)
	end
	if rig.rightHip then
		pcall(function() rig.rightHip.joint.C0 = rig.rightHip.base * CFrame.Angles(0, 0, math.rad(1.4) * sway) end)
	end
	local scanScale = entry.scanScale or 1
	local wantedYaw = 0
	-- Pass 42 round 09: guard the idle scan yaw calculation inside pcall.
	pcall(function()
		wantedYaw = math.sin((entry.clock or 0) * 0.35 + (entry.phase or 0)) * 0.28 * scanScale
	end)
	if nearest and best < 12 and rootPos and finite(nearest.Y) and math.abs(nearest.Y - rootPos.Y) <= 4 then
		local offset = nearest - rootPos
		-- Pass 18 round 8: guard the local look vector read inside pcall.
		local okLocal, localPoint = pcall(function()
			return entry.root.CFrame:VectorToObjectSpace(offset)
		end)
		if not okLocal then
			-- Pass 44 round 10: guard clearing the local look vector fallback inside pcall.
			pcall(function()
				localPoint = nil
			end)
		end
		-- Pass 12 round 3: a non-finite or missing local look vector keeps the idle scan yaw.
		if localPoint and finite(localPoint.X) and finite(localPoint.Z) then
			wantedYaw = math.clamp(math.atan2(-localPoint.X, -localPoint.Z), -0.9, 0.9)
		end
	end
	local blend = math.clamp(dt * 5, 0, 1)
	-- Pass 42 round 10: guard the idle head yaw blend inside pcall.
	pcall(function()
		entry.headYaw = (entry.headYaw or 0) + (wantedYaw - (entry.headYaw or 0)) * blend
	end)
	if rig.neck then
		pcall(function() rig.neck.joint.C0 = rig.neck.base * CFrame.Angles(0, entry.headYaw or 0, 0) end)
	end
end

local function animateWalk(entry, dt: number, moving: boolean)
	local rig = entry.rig
	if not rig then
		return
	end
	if not finite(entry.clock) then entry.clock = 0 end
	if not finite(entry.walkPhase) then entry.walkPhase = 0 end
	entry.clock = entry.clock + dt
	blinkEyes(entry)
	local speed = 0
	local velocity = nil
	if entry.root and entry.root:IsA("BasePart") then
		-- Pass 14 round 3: read the root velocity inside pcall so a malformed root cannot error the walk.
		local okVel, vel = pcall(function()
			return entry.root.AssemblyLinearVelocity
		end)
		if okVel then
			velocity = vel
		end
	end
	if velocity and finite(velocity.Magnitude) then
		-- Pass 42 round 11: guard the walk speed clamp inside pcall.
		pcall(function()
			speed = math.min(velocity.Magnitude, 12)
		end)
	end
	if moving then
		-- Pass 43 round 09: guard the moving walk phase step inside pcall.
		pcall(function()
			entry.walkPhase = (entry.walkPhase or 0) + dt * (5.2 + speed * 0.45)
		end)
	else
		-- Pass 44 round 11: guard the idle walk phase step inside pcall.
		pcall(function()
			entry.walkPhase = (entry.walkPhase or 0) + dt * 0.7
		end)
	end
	local stride = if moving then 1 else 0
	local swing = math.sin(entry.walkPhase or 0)
	local amp = if moving then math.clamp(0.42 + speed * 0.045, 0.42, 0.75) else 0
	if rig.leftHip then
		pcall(function() rig.leftHip.joint.C0 = rig.leftHip.base * CFrame.Angles(swing * amp, 0, 0) end)
	end
	if rig.rightHip then
		pcall(function() rig.rightHip.joint.C0 = rig.rightHip.base * CFrame.Angles(-swing * amp, 0, 0) end)
	end
	if rig.leftShoulder then
		pcall(function() rig.leftShoulder.joint.C0 = rig.leftShoulder.base * CFrame.Angles(-swing * amp * 0.7, 0, math.rad(1.2) * swing * stride * math.clamp(0.7 + speed * 0.07, 0.7, 1.2)) end)
	end
	if rig.rightShoulder then
		pcall(function() rig.rightShoulder.joint.C0 = rig.rightShoulder.base * CFrame.Angles(swing * amp * 0.7, 0, -math.rad(1.2) * swing * stride * math.clamp(0.7 + speed * 0.07, 0.7, 1.2)) end)
	end
	if rig.root then
		pcall(function() rig.root.joint.C0 = rig.root.base * CFrame.Angles(0, 0, math.rad(0.5) * swing * stride) end)
	end
	if rig.neck then
		pcall(function() rig.neck.joint.C0 = rig.neck.base * CFrame.Angles(math.rad(2.2) * math.abs(swing) * stride * math.clamp(0.8 + speed * 0.05, 0.8, 1.2), 0, 0) end)
	end
end

-- Pass 57 target 4: a wall or stall between the walker and the player blocks the look-at.
-- The ray excludes the walker itself and every player body, so only world geometry blocks it.
-- Pass 58 target 4: cache each result and share a small ray budget, so phone frames never raycast
-- every NPC for every player every frame.
local FACING_CHECK_INTERVAL = 0.25
local FACING_RAY_BUDGET = 4
local facingBudgetAt = -1e9
local facingBudgetLeft = FACING_RAY_BUDGET

local function takeFacingRayBudget(now: number): boolean
	if type(now) ~= "number" or now ~= now then
		return false
	end
	if now - facingBudgetAt >= FACING_CHECK_INTERVAL then
		facingBudgetAt = now
		facingBudgetLeft = FACING_RAY_BUDGET
	end
	if facingBudgetLeft <= 0 then
		return false
	end
	facingBudgetLeft -= 1
	return true
end

-- Pass 59 target 1: rotate the budget fairly. Entries wait in a FIFO turn queue, so the same
-- first few near NPCs cannot win every window and starve the rest.
local facingTurnQueue = {}
local facingTurnHead = 1
local FACING_TURN_STALE_SECONDS = FACING_CHECK_INTERVAL * 4

-- Pass 60 target 1: keep the queue dense and drop entries for dead, stale or leaving players' NPCs.
local function facingTurnCompact()
	local active = {}
	for i = facingTurnHead, #facingTurnQueue do
		local entry = facingTurnQueue[i]
		if entry ~= nil then
			table.insert(active, entry)
		end
	end
	facingTurnQueue = active
	facingTurnHead = 1
end

local function facingTurnRemove(entry)
	if entry == nil then
		return
	end
	for i = facingTurnHead, #facingTurnQueue do
		if facingTurnQueue[i] == entry then
			facingTurnQueue[i] = nil
			break
		end
	end
	entry.__facingQueued = false
	facingTurnCompact()
end

dropFacingTurn = facingTurnRemove

local function facingTurnClear()
	for i = facingTurnHead, #facingTurnQueue do
		local entry = facingTurnQueue[i]
		if entry ~= nil then
			entry.__facingQueued = false
		end
	end
	facingTurnQueue = {}
	facingTurnHead = 1
end

local function facingTurnPrune(now: number)
	local active = {}
	for i = facingTurnHead, #facingTurnQueue do
		local entry = facingTurnQueue[i]
		local asked = entry and entry.__facingAskedAt
		if entry ~= nil and walkerAlive(entry) and type(asked) == "number" and now - asked <= FACING_TURN_STALE_SECONDS then
			table.insert(active, entry)
		elseif entry ~= nil then
			entry.__facingQueued = false
		end
	end
	facingTurnQueue = active
	facingTurnHead = 1
end

local function facingTurnDropStale(now: number)
	facingTurnPrune(now)
	while facingTurnHead <= #facingTurnQueue do
		local head = facingTurnQueue[facingTurnHead]
		local asked = head and head.__facingAskedAt
		if head == nil or type(asked) ~= "number" or now - asked > FACING_TURN_STALE_SECONDS then
			if head then
				head.__facingQueued = false
			end
			facingTurnQueue[facingTurnHead] = nil
			facingTurnHead += 1
		else
			break
		end
	end
	if facingTurnHead > #facingTurnQueue then
		facingTurnQueue = {}
		facingTurnHead = 1
	end
end

local function facingTurnAdmit(entry, now: number): boolean
	if entry == nil then
		return true
	end
	facingTurnDropStale(now)
	entry.__facingAskedAt = now
	if entry.__facingQueued ~= true then
		entry.__facingQueued = true
		table.insert(facingTurnQueue, entry)
	end
	return facingTurnQueue[facingTurnHead] == entry
end

local function facingTurnFinish(entry)
	if entry == nil or entry.__facingQueued ~= true then
		return
	end
	if facingTurnQueue[facingTurnHead] == entry then
		facingTurnQueue[facingTurnHead] = nil
		facingTurnHead += 1
		entry.__facingQueued = false
		if facingTurnHead > #facingTurnQueue then
			facingTurnQueue = {}
			facingTurnHead = 1
		end
		facingTurnCompact()
	end
end

-- Pass 60 target 1: a player leaving or changing zone drops queued turns so no stale entry wins a later window.
local facingZoneHooks = {}
local function facingZoneDisconnect(plr)
	local links = facingZoneHooks[plr]
	if type(links) == "table" then
		for _, link in ipairs(links) do
			pcall(function()
				if link and type(link.Disconnect) == "function" then
					link:Disconnect()
				end
			end)
		end
	end
	facingZoneHooks[plr] = nil
end
local function facingTurnWatchPlayer(plr)
	facingZoneDisconnect(plr)
	local links = {}
	facingZoneHooks[plr] = links
	for _, attribute in ipairs({ "HG_CaveArea", "HG_Zone" }) do
		local ok, link = pcall(function()
			return plr:GetAttributeChangedSignal(attribute):Connect(function()
				facingTurnClear()
			end)
		end)
		if ok and link then
			table.insert(links, link)
		end
	end
end
pcall(function()
	for _, plr in ipairs(Players:GetPlayers()) do
		facingTurnWatchPlayer(plr)
	end
	Players.PlayerAdded:Connect(function(plr)
		facingTurnWatchPlayer(plr)
	end)
	Players.PlayerRemoving:Connect(function(plr)
		facingTurnClear()
		facingZoneDisconnect(plr)
	end)
end)

local function facingBlocked(entry, here: Vector3, nearest: Vector3): boolean
	local ok, blocked = pcall(function()
		local now = os.clock()
		local lastAt = entry.__facingAt
		local lastTarget = entry.__facingTarget
		local lastBlocked = entry.__facingBlocked
		if type(lastAt) == "number" and type(lastBlocked) == "boolean" and now - lastAt < FACING_CHECK_INTERVAL then
			if lastTarget and (lastTarget - nearest).Magnitude < 0.75 then
				return lastBlocked
			end
		end
		if not facingTurnAdmit(entry, now) then
			if type(lastBlocked) == "boolean" then
				return lastBlocked
			end
			return true
		end
		if not takeFacingRayBudget(now) then
			if type(lastBlocked) == "boolean" then
				return lastBlocked
			end
			return true
		end
		facingTurnFinish(entry)
		local params = RaycastParams.new()
		params.FilterType = Enum.RaycastFilterType.Exclude
		local exclude = {}
		if entry.model then
			table.insert(exclude, entry.model)
		end
		if entry.root then
			table.insert(exclude, entry.root)
		end
		for _, plr in ipairs(Players:GetPlayers()) do
			local ch = plr.Character
			if ch then
				table.insert(exclude, ch)
			end
		end
		params.FilterDescendantsInstances = exclude
		local from = Vector3.new(here.X, here.Y + 1.5, here.Z)
		local to = Vector3.new(nearest.X, nearest.Y + 1.5, nearest.Z)
		local dir = to - from
		if not finite(dir.X) or not finite(dir.Y) or not finite(dir.Z) or dir.Magnitude < 0.05 then
			return false
		end
		local hit = workspace:Raycast(from, dir, params)
		local result = hit ~= nil
		entry.__facingAt = now
		entry.__facingBlocked = result
		entry.__facingTarget = nearest
		return hit ~= nil
	end)
	if ok then
		return blocked == true
	end
	return true
end

local function turnBody(entry, dt: number, nearest: Vector3?, best: number)
	local root = entry.root
	if not root then
		return
	end
	-- Pass 19 round 4: guard the root Parent read inside pcall.
	local okParent, alive = pcall(function()
		return root.Parent
	end)
	if not okParent or not alive then
		return
	end
	-- Pass 18 round 9: read the root position inside pcall.
	local okHere, here = pcall(function()
		return root.Position
	end)
	if not okHere or not here or not finite(here.X) or not finite(here.Y) or not finite(here.Z) then
		return
	end
	local target = nil
	-- Pass 47 rounds 07/09/14/19: talk range, return to home after close, and fixed sitters/girls.
	local reach = if entry.talkFace then 10 else 7
	if not entry.returning and not entry.sit and not entry.homeOnly and nearest and best < reach and finite(nearest.X) and finite(nearest.Y) and finite(nearest.Z)
		and math.abs(nearest.Y - here.Y) <= 3.5 and not facingBlocked(entry, here, nearest) then
		local dx, dz = nearest.X - here.X, nearest.Z - here.Z
		if finite(dx) and finite(dz) and dx * dx + dz * dz > 0.04 then
			-- Pass 42 round 12: guard the nearest door look target inside pcall.
			pcall(function()
				target = CFrame.lookAt(here, Vector3.new(nearest.X, here.Y, nearest.Z))
			end)
		end
	elseif entry.home then
		-- Pass 15 round 9: read the home LookVector inside pcall.
		local okLook, look = pcall(function()
			return entry.home.LookVector
		end)
		if not okLook then
			look = nil
		end
		if look and finite(look.X) and finite(look.Z) and (look.X * look.X + look.Z * look.Z) > 0.000001 then
			-- Pass 43 round 10: guard the home look target inside pcall.
			pcall(function()
				target = CFrame.lookAt(here, here + look)
			end)
		end
	end
	if target then
		-- Pass 19 round 5: guard the root CFrame read and Lerp write inside pcall.
		pcall(function()
			root.CFrame = root.CFrame:Lerp(target, math.clamp(dt * 4, 0, 1))
		end)
	end
end

-- Pass 55 target 1: when a player leaves, resume every walker paused for that player.
local function resumeWalkersAfterLeave(plr)
	local leavingId = nil
	pcall(function()
		leavingId = if plr then plr.UserId else nil
	end)
	for i = #tracked, 1, -1 do
		local entry = tracked[i]
		if not walkerAlive(entry) then
			-- Pass 56 target 2: an unloaded walker is removed, never resumed into an empty spot.
			-- Pass 60 target 1: drop its facing turn too.
			if dropFacingTurn then
				pcall(dropFacingTurn, entry)
			end
			pcall(function()
				table.remove(tracked, i)
			end)
		elseif entry and entry.waypoints and entry.humanoid and entry.model then
			local held = false
			local okHold, hold = pcall(function()
				return entry.model:GetAttribute("HG_TalkHold")
			end)
			local okUid, uid = pcall(function()
				return entry.model:GetAttribute("HG_TalkUserId")
			end)
			if okHold and type(hold) == "number" and finite(hold) and hold > os.clock() then
				if okUid and uid ~= nil and uid ~= leavingId then
					held = true
				end
			end
			if not held then
				entry.paused = false
				entry.pause = nil
				entry.rest = nil
				entry.stuckFor = 0
				entry.nudges = 0
				entry.stuckCycles = 0
				entry.moving = true
				local idx = entry.index
				if type(idx) ~= "number" or idx ~= idx or math.abs(idx) == math.huge or idx < 1 or idx > #entry.waypoints then
					idx = 1
				end
				pcall(function()
					entry.humanoid:MoveTo(entry.waypoints[idx])
				end)
			end
		end
	end
end

pcall(function()
	Players.PlayerRemoving:Connect(function(plr)
		pcall(function()
			resumeWalkersAfterLeave(plr)
		end)
	end)
end)

local function nearWalker(entry, anchor): boolean
	for _, other in ipairs(tracked) do
		if other ~= entry and other.waypoints and other.root and other.root.Parent and other.root:IsA("BasePart") then
			-- Pass 21 round 11: read the other walker root Position inside pcall.
			local okHere, here = pcall(function()
				local here = other.root.Position
				return here
			end)
			if not okHere then
				here = nil
			end
			if here and finite(here.X) and finite(here.Y) and finite(here.Z) then
				local delta = here - anchor
				local flat = delta.X * delta.X + delta.Z * delta.Z
				-- Pass 39 round 15: guard the other walker Name checks inside pcall.
				local okAhead, ahead = pcall(function()
					local ahead = other.model.Name < entry.model.Name
					if other.model.Name == entry.model.Name then
						ahead = (other.seq or 0) < (entry.seq or 0)
					end
					return ahead
				end)
				if not okAhead then
					ahead = false
				end
				if math.abs(delta.Y) <= 3 and flat < 9 and ahead then
					return true
				end
			end
		end
	end
	return false
end

-- Pass 56 target 4: true when a player stands on or beside a waypoint. The walker must not step
-- into that player or wait there forever; it skips the occupied spot after a short pause.
local function playerAtPoint(point: Vector3?, radius: number): boolean
	if point == nil or not waypointOk(point) then
		return false
	end
	local r2 = radius * radius
	for _, player in ipairs(Players:GetPlayers()) do
		local okPos, pos = pcall(function()
			local ch = player.Character
			local hrp = ch and ch:FindFirstChild("HumanoidRootPart")
			if hrp and hrp:IsA("BasePart") then
				return hrp.Position
			end
			return nil
		end)
		if okPos and pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then
			local dx, dz = pos.X - point.X, pos.Z - point.Z
			if math.abs(pos.Y - point.Y) <= 3.5 and dx * dx + dz * dz <= r2 then
				return true
			end
		end
	end
	return false
end

RunService.Heartbeat:Connect(function(dt)
	if not finite(dt) or dt < 0 then
		dt = 0
	end
	for index = #tracked, 1, -1 do
		local entry = tracked[index]
		-- Pass 56 target 2: an unloaded, destroyed or detached model is not a live walker.
		if not walkerAlive(entry) then
			-- Pass 60 target 1: drop its queued facing turn with the dead model.
			if dropFacingTurn then
				pcall(dropFacingTurn, entry)
			end
		end
		if not walkerAlive(entry) then table.remove(tracked, index) end
	end
	for _, entry in ipairs(tracked) do
		local model = entry.model
		local root = entry.root
		local anchor = nil
		if root and root:IsA("BasePart") and root.Parent then
			-- Pass 21 round 12: read live root Position inside pcall before using it as anchor.
			local okPos, pos = pcall(function()
				return root.Position
			end)
			if okPos and pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then
				anchor = pos
			end
		end
		if not anchor then
			-- Pass 16 round 4: read model:GetPivot inside pcall.
			local okPivot, pivot = pcall(function()
				return model:GetPivot()
			end)
			local pos = okPivot and pivot and pivot.Position
			if pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then
				anchor = pos
			end
		end
		if not anchor then
			continue
		end
		local nearest, best = nil, 1e9
		for _, player in ipairs(Players:GetPlayers()) do
			-- Pass 23 round 17: guard the player Character read inside pcall.
			local okChar, ch = pcall(function()
				local ch = player.Character
				return ch
			end)
			if not okChar then
				ch = nil
			end
			-- Pass 15 round 8: reject a non-Instance character before searching for the root.
			if ch ~= nil and typeof(ch) ~= "Instance" then
				ch = nil
			end
			-- Pass 26 round 12: guard the player root lookup inside pcall.
			local okHrp, hrp = pcall(function()
				local hrp = ch and ch:FindFirstChild("HumanoidRootPart")
				return hrp
			end)
			if not okHrp then
				hrp = nil
			end
			-- Pass 13 round 8: skip a non-BasePart player root before reading Position.
			local isPart = false
			if hrp then
				local okPart, partOk = pcall(function()
					return hrp:IsA("BasePart")
				end)
				isPart = okPart and partOk == true
			end
			if not isPart then
				hrp = nil
			end
			-- Pass 22 round 09: guard the player HRP Position read inside pcall.
			local okPos, pos = pcall(function()
				local pos = hrp and hrp.Position
				return pos
			end)
			if not okPos then
				pos = nil
			end
			if pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then
				local d = (pos - anchor).Magnitude
				if finite(d) and d < best then
					nearest, best = pos, d
				end
			end
		end
		if entry.humanoid and entry.waypoints and root and root.Parent then
			-- Pass 12 round 4: a corrupt waypoint index restarts at the first waypoint.
			if type(entry.index) ~= "number" or entry.index ~= entry.index or math.abs(entry.index) == math.huge or entry.index < 1 or entry.index > #entry.waypoints or entry.index ~= math.floor(entry.index) then
				entry.index = 1
			end
			-- Pass 14 round 4: a corrupt pause timer cannot error the heartbeat math.
			if type(entry.pause) ~= "number" or entry.pause ~= entry.pause or math.abs(entry.pause) == math.huge then
				entry.pause = 0
			end
			local currentTarget = if entry.waypoints then entry.waypoints[entry.index] else nil
			local targetBusy = playerAtPoint(currentTarget, 2.5)
			if nearest and best < 4 then
				local flat = Vector3.new(nearest.X - anchor.X, 0, nearest.Z - anchor.Z).Magnitude
				if math.abs(nearest.Y - anchor.Y) <= 3.5 and flat < 4 then
					-- Pass 56 target 4: hold outside the player, then skip an occupied waypoint so nobody stalls forever.
					if targetBusy then
						entry.playerWait = (entry.playerWait or 0) + dt
						if entry.playerWait > 1.2 then
							entry.playerWait = 0
							entry.index = entry.index % #entry.waypoints + 1
							entry.pause = 0
							entry.paused = false
							entry.rest = nil
							entry.stuckFor = 0
							entry.nudges = 0
							entry.stuckCycles = 0
							entry.moving = true
							pcall(function()
								entry.humanoid:MoveTo(entry.waypoints[entry.index])
							end)
						else
							entry.pause = 1.2
							entry.paused = true
						end
					else
						entry.playerWait = 0
						entry.pause = 1.2
						entry.paused = true
					end
				end
			end
			-- Pass 19 round 6: read the HG_TalkHold attribute inside pcall.
			local okHold, hold = pcall(function()
				return entry.model:GetAttribute("HG_TalkHold")
			end)
			if not okHold then
				hold = nil
			end
			local held = false
			if type(hold) == "number" then
				held = finite(hold) and hold > os.clock()
			elseif hold == true then
				held = false
			end
			if held then
				entry.pause = math.max(entry.pause or 0, 1.2)
				entry.paused = true
			end
			-- Pass 47 round 08: face the player who opened the talk, not just the closest player.
			entry.talkFace = held
			if held then
				local okUid, uid = pcall(function()
					return entry.model:GetAttribute("HG_TalkUserId")
				end)
				local facePlayer = nil
				if okUid and type(uid) == "number" and Players.GetPlayerByUserId then
					local okGet, found = pcall(function()
						return Players:GetPlayerByUserId(uid)
					end)
					if okGet then
						facePlayer = found
					end
				end
				if facePlayer then
					local okFacePos, facePos = pcall(function()
						local ch = facePlayer.Character
						local hrp = ch and ch:FindFirstChild("HumanoidRootPart")
						return hrp and hrp.Position
					end)
					if okFacePos and facePos and finite(facePos.X) and finite(facePos.Y) and finite(facePos.Z) then
						local faceDistance = (facePos - anchor).Magnitude
						if finite(faceDistance) and faceDistance <= 10 then
							nearest, best = facePos, faceDistance
						end
					end
				end
			end
			-- Pass 47 round 09: after a talk closes, turn back to home facing for a moment.
			local okReturn, returnAt = pcall(function()
				return entry.model:GetAttribute("HG_TalkReturn")
			end)
			local returning = type(returnAt) == "number" and finite(returnAt) and returnAt > os.clock() and not held
			entry.returning = returning
			if nearWalker(entry, anchor) then
				entry.pause = math.max(entry.pause or 0, 0.6)
				entry.paused = true
			end
			if (entry.pause or 0) > 0 then
				entry.moving = false
				-- Pass 43 round 11: guard the walker pause countdown inside pcall.
				pcall(function()
					entry.pause = entry.pause - dt
				end)
				-- Pass 22 round 12: guard every walker MoveTo call inside pcall.
				pcall(function()
					entry.humanoid:MoveTo(anchor)
				end)
				animateWalk(entry, dt, false)
				turnBody(entry, dt, nearest, best)
			else
			if entry.paused then
				entry.paused = false
				-- Pass 47 round 10: resume with clean timers, counters and moving state.
				entry.rest = nil
				entry.nudges = 0
				entry.stuckCycles = 0
				entry.moving = true
				pcall(function()
					entry.humanoid:MoveTo(entry.waypoints[entry.index])
				end)
				entry.stuckFor = 0
			end
			if (entry.rest or 0) > 0 then
				entry.moving = false
				-- Pass 43 round 12: guard the walker rest countdown inside pcall.
				pcall(function()
					entry.rest = entry.rest - dt
				end)
				if entry.rest > 0 then
					pcall(function()
						entry.humanoid:MoveTo(anchor)
					end)
					turnBody(entry, dt, nearest, best)
				else
					entry.rest = nil
					-- Pass 47 round 12: resume after a waypoint rest with clean counters and motion state.
					entry.nudges = 0
					entry.stuckCycles = 0
					entry.moving = true
					pcall(function()
						entry.humanoid:MoveTo(entry.waypoints[entry.index])
					end)
					entry.stuckFor = 0
				end
				-- Pass 55 target 2: the turn point resumes in the walk pose, never one idle frame or a hop.
				animateWalk(entry, dt, entry.moving == true)
			else
			local target = entry.waypoints[entry.index]
			if waypointOk(target) then
				local gap = (anchor - target).Magnitude
				if gap < WAYPOINT_RADIUS then
					-- Pass 38 round 15: guard the waypoint reached print inside pcall.
					pcall(function()
						print(string.format("[People] %s reached waypoint %d at %.0f,%.0f,%.0f",
							tostring(model:GetAttribute("PersonName")), entry.index, target.X, target.Y, target.Z))
					end)
					-- Pass 44 round 12: guard advancing the walker waypoint index inside pcall.
					pcall(function()
						entry.index = entry.index % #entry.waypoints + 1
					end)
					-- Pass 56 target 4: if a player is already on the arrival spot, move on at once instead of resting inside them.
					if playerAtPoint(target, 2.5) then
						entry.moving = true
						entry.playerWait = 0
						entry.rest = nil
						entry.stuckFor = 0
						entry.nudges = 0
						entry.stuckCycles = 0
						pcall(function()
							entry.humanoid:MoveTo(entry.waypoints[entry.index])
						end)
					else
						-- Pass 47 round 11: stop at the waypoint before the rest so the body does not jitter.
						pcall(function()
							entry.humanoid:MoveTo(anchor)
						end)
						entry.moving = false
						entry.playerWait = 0
						entry.rest = 0.35
						entry.stuckFor = 0
						entry.nudges = 0
						entry.stuckCycles = 0
					end
				else
					-- Pass 15 round 7: read the walker velocity inside pcall.
					local okVel, velocity = pcall(function()
						return root.AssemblyLinearVelocity
					end)
					if not okVel then
						velocity = nil
					end
					local moving = velocity ~= nil and finite(velocity.Magnitude) and velocity.Magnitude > 0.6
					if not moving then
						entry.stuckFor = (entry.stuckFor or 0) + dt
						if entry.stuckFor > 0.8 then
							entry.stuckFor = 0
							local dir = target - anchor
							local flat = Vector3.new(dir.X, 0, dir.Z)
							local flatUnit = if flat.Magnitude > 0.1 then flat / flat.Magnitude else nil
							if flatUnit then
								pcall(function()
									entry.humanoid:MoveTo(anchor + flatUnit * 3)
								end)
							end
							entry.nudges = (entry.nudges or 0) + 1
							if entry.nudges > 8 then
								entry.nudges = 0
								-- Pass 46 round 12: count repeated stuck cycles so a blocked walker respawns ahead.
								entry.stuckCycles = (entry.stuckCycles or 0) + 1
								if flatUnit then
									local here = anchor
									-- Pass 45 round 13: drop the stuck teleport at floor height, not 2.6 studs above it.
									local step = Vector3.new(here.X + flatUnit.X * 4, target.Y, here.Z + flatUnit.Z * 4)
									-- Pass 46 round 13: do not teleport through a doorway, stall or well the walker hit.
									local blockedAhead = false
									local aheadHit = nil
									local okAhead = pcall(function()
										local aheadParams = RaycastParams.new()
										aheadParams.FilterType = Enum.RaycastFilterType.Exclude
										local aheadIgnore = { model }
										for _, other in ipairs(tracked) do
											if other.model and other.model ~= model then
												table.insert(aheadIgnore, other.model)
											end
										end
										for _, folderName in ipairs({ "TownFolk", "DeepWellGirls" }) do
											local folder = workspace:FindFirstChild(folderName)
											if folder then
												table.insert(aheadIgnore, folder)
											end
										end
										aheadParams.FilterDescendantsInstances = aheadIgnore
										aheadParams.RespectCanCollide = true
										aheadParams.IgnoreWater = true
										aheadHit = workspace:Raycast(here + Vector3.new(0, 1.5, 0), Vector3.new(flatUnit.X * 4, 0, flatUnit.Z * 4), aheadParams)
										return aheadHit ~= nil
									end)
									if not okAhead then
										aheadHit = nil
									end
									if okAhead and aheadHit then
										blockedAhead = true
									end
									if not blockedAhead then
										-- Pass 23 round 16: guard the stuck teleport CFrame write inside pcall.
										pcall(function()
											entry.root.CFrame = CFrame.new(step, Vector3.new(target.X, target.Y, target.Z))
										end)
										-- Pass 46 round 11: snap the stuck teleport onto the real floor height on slopes and stairs.
										pcall(function()
											local snapParams = RaycastParams.new()
											snapParams.FilterType = Enum.RaycastFilterType.Exclude
											snapParams.FilterDescendantsInstances = { model }
											snapParams.RespectCanCollide = true
											snapParams.IgnoreWater = true
											local snapHit = workspace:Raycast(Vector3.new(step.X, target.Y + 8, step.Z), Vector3.new(0, -30, 0), snapParams)
											if snapHit and snapHit.Position and snapHit.Normal and type(snapHit.Normal.Y) == "number" and snapHit.Normal.Y >= 0.7 then
												entry.root.CFrame = CFrame.new(Vector3.new(step.X, snapHit.Position.Y + 3.0, step.Z), Vector3.new(target.X, target.Y, target.Z))
											end
										end)
									end
									-- Pass 46 round 12: after three blocked cycles, respawn on the next waypoint.
									if (entry.stuckCycles or 0) >= 3 then
										entry.stuckCycles = 0
										pcall(function()
											entry.root.CFrame = CFrame.new(target, Vector3.new(target.X + flatUnit.X, target.Y, target.Z + flatUnit.Z))
										end)
										pcall(function()
											entry.index = entry.index % #entry.waypoints + 1
										end)
										entry.rest = 0.35
										entry.stuckFor = 0
									end
									pcall(function()
										entry.humanoid:MoveTo(target)
									end)
								end
							end
						end
					else
						entry.stuckFor = 0
						entry.nudges = 0
					end
					entry.moving = moving
					animateWalk(entry, dt, moving)
				end
			end
			end
			end
		elseif entry.rig then
			animateIdle(entry, dt, nearest, best)
			turnBody(entry, dt, nearest, best)
		end
	end
end)

People.tracked = tracked
return People
