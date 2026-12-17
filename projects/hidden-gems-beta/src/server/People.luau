--!nonstrict
-- ServerScriptService/BetaServer/People
-- NPC pass 1: one builder for every person in the build. Every model is an NPC model that People
-- built, never a player. Each one is the stock blocky R6 character from
-- CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6), with a real Humanoid.
--
-- Look: flat classic clothing from public Roblox catalog Shirt and Pants ids (asset type 11 and
-- 12), stock R6 body colours and default blocky scale. No R15 parts, no welded hair, hat, apron,
-- prop or stool, no NameBoard or BubbleBoard, no name or health over the head. The name is in
-- the PersonName attribute and is only shown by TalkBox after a talk.
--
-- Idle: R6 joint C0 only. A light shoulder sway and a head turn to a nearby player, plus a
-- smooth body turn when the player is close. Walkers use the R6 hips and shoulders through C0.
-- Nothing here is targetable by the pickaxe, breakable, or counted as a creature.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local People = {}

local tracked: { any } = {}

-- R6 Motor6D joints. C0 is the only transform this module writes.
local JOINT_NAMES = {
	root = "RootJoint",
	neck = "Neck",
	leftShoulder = "Left Shoulder",
	rightShoulder = "Right Shoulder",
	leftHip = "Left Hip",
	rightHip = "Right Hip",
}

local function finiteNumber(value): boolean
	return type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge
end

local function finitePoint(point): boolean
	if point == nil then
		return false
	end
	local ok, x, y, z = pcall(function()
		return point.X, point.Y, point.Z
	end)
	return ok and finiteNumber(x) and finiteNumber(y) and finiteNumber(z)
end

local function isModelInstance(value): boolean
	if not value then
		return false
	end
	local ok, isModel = pcall(function()
		return value:IsA("Model")
	end)
	return ok and isModel
end

local function catalogId(value): boolean
	return finiteNumber(value) and value > 0 and value % 1 == 0
end

local function safeWalkSpeed(value): number
	if not finiteNumber(value) or value <= 0 then
		return 5
	end
	return value
end

local function faceOn(head: BasePart, accent: Color3)
	local gui = Instance.new("SurfaceGui")
	gui.Name = "Face"
	gui.Face = Enum.NormalId.Front
	gui.CanvasSize = Vector2.new(100, 100)
	gui.Parent = head
	for _, x in ipairs({ 0.31, 0.59 }) do
		local e = Instance.new("Frame")
		e.BackgroundColor3 = Color3.fromRGB(48, 36, 34)
		e.BorderSizePixel = 0
		e.Position = UDim2.fromScale(x, 0.38)
		e.Size = UDim2.fromScale(0.1, 0.14)
		e.Parent = gui
		local c = Instance.new("UICorner")
		c.CornerRadius = UDim.new(1, 0)
		c.Parent = e
	end
	local mouth = Instance.new("Frame")
	mouth.BackgroundColor3 = accent
	mouth.BorderSizePixel = 0
	mouth.Position = UDim2.fromScale(0.4, 0.66)
	mouth.Size = UDim2.fromScale(0.2, 0.05)
	mouth.Parent = gui
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(1, 0)
	c.Parent = mouth
end

-- cfg: id, name, role, skin, shirt, trousers, accent, shirtId, pantsId, lines { }
-- height, width, hair and hat fields from the old R15 table are accepted and ignored: R6 stays
-- stock blocky, and hair and hats are not welded parts.
function People.build(cfg): Model?
	if type(cfg) ~= "table" then
		warn("[People] build needs a config table")
		return nil
	end
	if type(cfg.id) ~= "string" or cfg.id == "" then
		warn("[People] build needs a non-empty string id")
		return nil
	end
	local desc = Instance.new("HumanoidDescription")
	desc.HeadColor = cfg.skin
	desc.TorsoColor = cfg.shirt
	desc.LeftArmColor = cfg.shirt
	desc.RightArmColor = cfg.shirt
	desc.LeftLegColor = cfg.trousers
	desc.RightLegColor = cfg.trousers
	desc.HeightScale = 1
	desc.WidthScale = 1
	desc.DepthScale = 1
	desc.HeadScale = 1
	desc.BodyTypeScale = 0
	desc.ProportionScale = 0
	desc.GraphicTShirt = 0
	if catalogId(cfg.shirtId) then
		desc.Shirt = cfg.shirtId
	end
	if catalogId(cfg.pantsId) then
		desc.Pants = cfg.pantsId
	end

	local ok, model = pcall(function()
		return Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)
	end)
	if not ok or not model then
		warn("[People] R6 rig failed for " .. tostring(cfg.id) .. ": " .. tostring(model))
		desc:Destroy()
		return nil
	end
	local okModel, isModel = pcall(function()
		return model:IsA("Model")
	end)
	if not okModel or not isModel then
		warn("[People] R6 rig is not a Model for " .. tostring(cfg.id))
		pcall(function() model:Destroy() end)
		desc:Destroy()
		return nil
	end
	desc:Destroy()

	model.Name = "Person_" .. cfg.id
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		warn("[People] R6 rig has no Humanoid for " .. tostring(cfg.id))
		model:Destroy()
		return nil
	end
	local head = model:FindFirstChild("Head")
	local torso = model:FindFirstChild("Torso")
	local root = model:FindFirstChild("HumanoidRootPart")
	if root then
		model.PrimaryPart = root
	end

	-- Stock R6 body colours: head and bare arms are skin, covered by the classic shirt and pants.
	for _, name in ipairs({ "Head", "Left Arm", "Right Arm" }) do
		local p = model:FindFirstChild(name)
		if p and p:IsA("BasePart") then
			p.Color = cfg.skin
			p.Material = Enum.Material.SmoothPlastic
		end
	end
	if torso and torso:IsA("BasePart") then
		torso.Color = cfg.shirt
		torso.Material = Enum.Material.SmoothPlastic
	end
	for _, name in ipairs({ "Left Leg", "Right Leg" }) do
		local p = model:FindFirstChild(name)
		if p and p:IsA("BasePart") then
			p.Color = cfg.trousers
			p.Material = Enum.Material.SmoothPlastic
		end
	end
	if head and head:IsA("BasePart") then
		faceOn(head, cfg.accent or cfg.shirt or Color3.fromRGB(120, 92, 80))
	end

	-- No default Animate script from any source; movement and idle are owned below through C0.
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") then
			d.CanQuery = false
			d.CanTouch = false
		end
	end

	if humanoid then
		humanoid.MaxHealth = 1e6
		humanoid.Health = 1e6
		humanoid.BreakJointsOnDeath = false
		humanoid.DisplayName = cfg.name or cfg.id
		humanoid.NameDisplayDistance = 0
		humanoid.HealthDisplayDistance = 0
		humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
		humanoid.WalkSpeed = 5
		humanoid.AutoRotate = true
		humanoid:SetStateEnabled(Enum.HumanoidStateType.Jumping, false)
		humanoid:SetStateEnabled(Enum.HumanoidStateType.FallingDown, false)
		humanoid:SetStateEnabled(Enum.HumanoidStateType.Ragdoll, false)
		humanoid:SetStateEnabled(Enum.HumanoidStateType.Climbing, false)
		humanoid:SetStateEnabled(Enum.HumanoidStateType.Swimming, false)
	end

	model:SetAttribute("PersonId", cfg.id)
	model:SetAttribute("PersonName", cfg.name or cfg.id)
	model:SetAttribute("PersonRole", cfg.role or "idle")
	model:SetAttribute("PersonRig", "R6")
	model:SetAttribute("PersonLine", table.concat(cfg.lines or { "" }, " / "))
	return model
end

------------------------------------------------------------------------------
-- animation and behaviour, one loop for everybody

local function rigOf(model: Model): { [string]: { joint: Motor6D, base: CFrame } }
	local rig = {}
	for key, name in pairs(JOINT_NAMES) do
		local joint = model:FindFirstChild(name, true)
		if joint and joint:IsA("Motor6D") then
			rig[key] = { joint = joint, base = joint.C0 }
		end
	end
	return rig
end

-- put the feet of a rig on the floor and face a direction
local function place(model: Model, floorCF: CFrame)
	local root = model:FindFirstChild("HumanoidRootPart")
	local foot = model:FindFirstChild("Left Leg") or model:FindFirstChild("Right Leg") or model:FindFirstChild("LeftFoot") or model:FindFirstChild("RightFoot")
	if not root or not foot then
		model:PivotTo(floorCF)
		return
	end
	if not root:IsA("BasePart") or not foot:IsA("BasePart") then
		model:PivotTo(floorCF)
		return
	end
	local okCF, fx, fy, fz = pcall(function()
		return floorCF.Position.X, floorCF.Position.Y, floorCF.Position.Z
	end)
	local okLook, lx, ly, lz = pcall(function()
		return floorCF.LookVector.X, floorCF.LookVector.Y, floorCF.LookVector.Z
	end)
	if not okCF or not okLook or not finiteNumber(fx) or not finiteNumber(fy) or not finiteNumber(fz)
		or not finiteNumber(lx) or not finiteNumber(ly) or not finiteNumber(lz) then
		return
	end
	local feetY = (foot :: BasePart).Position.Y - (foot :: BasePart).Size.Y / 2
	local offset = root.Position.Y - feetY
	-- Pass 142: the home points in the dress table sit up to 3 studs above the street, so the people
	-- floated. The floor under the home point is now measured, and the feet go on that, not on the
	-- number in the table. A hit far from the point is ignored, so a home over a hole keeps its height.
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { model }
	params.IgnoreWater = true
	params.RespectCanCollide = true
	local floorY = floorCF.Position.Y
	local hit = workspace:Raycast(Vector3.new(floorCF.X, floorCF.Y + 6, floorCF.Z), Vector3.new(0, -40, 0), params)
	if hit and math.abs(hit.Position.Y - floorY) <= 4 then
		floorY = hit.Position.Y
	end
	local spot = Vector3.new(floorCF.X, floorY + offset, floorCF.Z)
	model:PivotTo(CFrame.lookAt(spot, spot + floorCF.LookVector))
end

People.place = place

-- a person who stays on the spot and turns to the nearest player
function People.stand(model: Model, home: CFrame)
	if not isModelInstance(model) or home == nil then
		return nil
	end
	local root = model:FindFirstChild("HumanoidRootPart")
	if root and root:IsA("BasePart") then
		root.Anchored = true
	end
	place(model, home)
	local entry = {
		model = model,
		home = home,
		root = root,
		rig = rigOf(model),
		phase = math.random() * math.pi * 2,
		headYaw = 0,
		idle = true,
	}
	for index = #tracked, 1, -1 do
		if tracked[index].model == model then
			table.remove(tracked, index)
		end
	end
	table.insert(tracked, entry)
	return entry
end

-- A sitter stands at the spot: there is no welded stool, and no fake sit part.
function People.sit(model: Model, seat: CFrame)
	return People.stand(model, seat)
end

-- a person who walks a round loop with the R6 walk gait
function People.walkLoop(model: Model, waypoints: { Vector3 }, speed: number?)
	if type(waypoints) ~= "table" or #waypoints < 2 then
		return nil
	end
	if not isModelInstance(model) then
		return nil
	end
	for _, point in ipairs(waypoints) do
		if not finitePoint(point) then
			return nil
		end
	end
	local first, second = waypoints[1], waypoints[2]
	if first.X == second.X and first.Y == second.Y and first.Z == second.Z then
		return nil
	end
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	local root = model:FindFirstChild("HumanoidRootPart")
	if not humanoid or not root then
		return nil
	end
	-- Pass 20 round 19: a NaN, infinite or negative walk speed falls back to 5.
	local rate = tonumber(speed)
	if rate == nil or rate ~= rate or rate == math.huge or rate == -math.huge or rate <= 0 then
		rate = 5
	end
	root.Anchored = false
	humanoid.WalkSpeed = safeWalkSpeed(rate)
	place(model, CFrame.lookAt(waypoints[1], waypoints[2]))
	local entry = {
		model = model,
		root = root,
		rig = rigOf(model),
		phase = math.random() * math.pi * 2,
		walkPhase = 0,
		humanoid = humanoid,
		waypoints = waypoints,
		index = 2,
		moving = false,
	}
	table.insert(tracked, entry)
	humanoid:MoveTo(waypoints[entry.index])
	entry.moving = true
	return entry
end

local function animateIdle(entry, dt: number, nearest: Vector3?, best: number)
	local rig = entry.rig
	if not rig then
		return
	end
	local t = os.clock()
	local breath = math.sin(t * 1.6 + (entry.phase or 0))
	-- A light shoulder sway, not a frozen pose: about 2 degrees, opposite on each arm.
	if rig.leftShoulder then
		rig.leftShoulder.joint.C0 = rig.leftShoulder.base * CFrame.Angles(0, 0, math.rad(2.0) * breath)
	end
	if rig.rightShoulder then
		rig.rightShoulder.joint.C0 = rig.rightShoulder.base * CFrame.Angles(0, 0, math.rad(-2.0) * breath)
	end
	if rig.leftHip then
		rig.leftHip.joint.C0 = rig.leftHip.base
	end
	if rig.rightHip then
		rig.rightHip.joint.C0 = rig.rightHip.base
	end
	local wantedYaw = 0
	if nearest and best < 12 and entry.root then
		local localPoint = entry.root.CFrame:VectorToObjectSpace(nearest)
		wantedYaw = math.clamp(math.atan2(-localPoint.X, -localPoint.Z), -1.05, 1.05)
	end
	local blend = math.clamp(dt * 5, 0, 1)
	entry.headYaw = (entry.headYaw or 0) + (wantedYaw - (entry.headYaw or 0)) * blend
	if rig.neck then
		rig.neck.joint.C0 = rig.neck.base * CFrame.Angles(0, 0, entry.headYaw or 0)
	end
end

local function animateWalk(entry, dt: number, moving: boolean)
	local rig = entry.rig
	if not rig then
		return
	end
	local speed = 0
	if entry.root and entry.root.AssemblyLinearVelocity then
		speed = math.min(entry.root.AssemblyLinearVelocity.Magnitude, 12)
	end
	if moving then
		entry.walkPhase = (entry.walkPhase or 0) + dt * (5.2 + speed * 0.45)
	else
		entry.walkPhase = (entry.walkPhase or 0) + dt * 0.7
	end
	local swing = math.sin(entry.walkPhase or 0)
	local amp = if moving then 0.62 else 0.05
	if rig.leftHip then
		rig.leftHip.joint.C0 = rig.leftHip.base * CFrame.Angles(0, 0, swing * amp)
	end
	if rig.rightHip then
		rig.rightHip.joint.C0 = rig.rightHip.base * CFrame.Angles(0, 0, -swing * amp)
	end
	if rig.leftShoulder then
		rig.leftShoulder.joint.C0 = rig.leftShoulder.base * CFrame.Angles(0, 0, -swing * amp * 0.7)
	end
	if rig.rightShoulder then
		rig.rightShoulder.joint.C0 = rig.rightShoulder.base * CFrame.Angles(0, 0, swing * amp * 0.7)
	end
	if rig.neck then
		rig.neck.joint.C0 = rig.neck.base
	end
end

-- Turn the whole body toward a player who comes close, and back to the home facing when alone.
local function turnBody(entry, dt: number, nearest: Vector3?, best: number)
	local root = entry.root
	if not root or not root.Parent then
		return
	end
	local target = nil
	if nearest and best < 7 then
		local dx, dz = nearest.X - root.Position.X, nearest.Z - root.Position.Z
		if dx * dx + dz * dz > 0.04 then
			target = CFrame.lookAt(root.Position, Vector3.new(nearest.X, root.Position.Y, nearest.Z))
		end
	elseif entry.home then
		target = CFrame.lookAt(root.Position, root.Position + entry.home.LookVector)
	end
	if target then
		root.CFrame = root.CFrame:Lerp(target, math.clamp(dt * 4, 0, 1))
	end
end

-- the bubble boards, the look-at and the walkers, at 10 Hz
local clock = 0
RunService.Heartbeat:Connect(function(dt)
	if not finiteNumber(dt) or dt < 0 then
		return
	end
	clock += dt
	-- Pass 11 round 7: a destroyed model leaves the tracked list instead of only being skipped, so
	-- every TownFolk rebuild does not leave nine dead entries in the loop forever.
	for index = #tracked, 1, -1 do
		local entry = tracked[index]
		if not entry.model.Parent then
			table.remove(tracked, index)
		end
	end
	for _, entry in ipairs(tracked) do
		local model = entry.model
		local root = entry.root
		local anchor = if root and root.Parent then root.Position else model:GetPivot().Position
		local nearest, best = nil, 1e9
		for _, player in ipairs(Players:GetPlayers()) do
			local ch = player.Character
			local hrp = ch and ch:FindFirstChild("HumanoidRootPart")
			if hrp then
				local d = (hrp.Position - anchor).Magnitude
				if d < best then
					nearest, best = hrp.Position, d
				end
			end
		end

		if entry.humanoid and entry.waypoints then
			local target = entry.waypoints[entry.index]
			local gap = (root.Position - target).Magnitude
			if gap < 4 then
				print(string.format("[People] %s reached waypoint %d at %.0f,%.0f,%.0f", model:GetAttribute("PersonName"), entry.index, target.X, target.Y, target.Z))
				entry.index = entry.index % #entry.waypoints + 1
				entry.humanoid:MoveTo(entry.waypoints[entry.index])
				entry.stuckFor = 0
			else
				local moving = root.AssemblyLinearVelocity.Magnitude > 0.6
				-- a humanoid can give up a few studs short: nudge it back on the line
				if not moving then
					entry.stuckFor = (entry.stuckFor or 0) + 0.1
					if entry.stuckFor > 0.8 then
						entry.stuckFor = 0
						local dir = target - root.Position
						local flat = Vector3.new(dir.X, 0, dir.Z)
						if flat.Magnitude > 0.1 then
							-- try a step three studs on, on the line to the waypoint
							entry.humanoid:MoveTo(root.Position + flat.Unit * 3)
						end
						entry.nudges = (entry.nudges or 0) + 1
						if entry.nudges > 8 then
							-- eight nudges without a waypoint: step him onto the line
							entry.nudges = 0
							local here = root.Position
							local step = Vector3.new(here.X + flat.Unit.X * 4, target.Y + 2.6, here.Z + flat.Unit.Z * 4)
							root.CFrame = CFrame.new(step, Vector3.new(target.X, target.Y, target.Z))
							entry.humanoid:MoveTo(target)
						end
					end
				else
					entry.stuckFor = 0
				end
				animateWalk(entry, dt, moving)
			end
		elseif entry.rig then
			animateIdle(entry, dt, nearest, best)
			turnBody(entry, dt, nearest, best)
		end
	end
end)

People.tracked = tracked
return People
