--!nonstrict
-- ServerScriptService/BetaServer/People
-- One builder for every person in the build: the nine Wellmouth folk and the Deep Well girls. Each one is
-- the standard R15 character with a real Humanoid, so the stock Roblox animations run (idle, walk,
-- sit). Looks come from body colour, a face, hair, a hat and a role prop, all in the bible palette.
-- Nobody here is targetable by the pickaxe, breakable, or counted as a creature.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local People = {}

-- the stock R15 animation ids from the default Roblox character
People.ANIM = {
	idle = "rbxassetid://507766666",
	walk = "rbxassetid://507777826",
	sit = "rbxassetid://2506281703",
	cheer = "rbxassetid://507770677",
}

local tracked: { any } = {}

local function weld(parent: Instance, target: BasePart, name: string, size: Vector3, offset: CFrame, colour: Color3, material: Enum.Material, shape: Enum.PartType?): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Color = colour
	p.Material = material
	p.Anchored = false
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Massless = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	if shape then
		p.Shape = shape
	end
	p.CFrame = target.CFrame * offset
	p.Parent = parent
	local joint = Instance.new("WeldConstraint")
	joint.Part0 = target
	joint.Part1 = p
	joint.Parent = p
	return p
end

local function board(parent: Instance, target: BasePart, name: string, size: Vector3, offset: CFrame, colour: Color3, text: string, textColour: Color3, rows: number): Part
	local p = weld(parent, target, name, size, offset, colour, Enum.Material.SmoothPlastic)
	for _, face in ipairs({ Enum.NormalId.Front, Enum.NormalId.Back }) do
		local gui = Instance.new("SurfaceGui")
		gui.Name = "Text"
		gui.Face = face
		gui.CanvasSize = Vector2.new(400, math.max(60, 70 * rows))
		gui.Parent = p
		local label = Instance.new("TextLabel")
		label.Size = UDim2.fromScale(0.94, 0.9)
		label.Position = UDim2.fromScale(0.03, 0.05)
		label.BackgroundTransparency = 1
		label.Font = Enum.Font.GothamMedium
		label.TextSize = 40
		label.TextWrapped = true
		label.TextColor3 = textColour
		label.Text = text
		label.Parent = gui
	end
	return p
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

local function nameTag(model: Model, head: BasePart, name: string)
	local p = weld(model, head, "NameBoard", Vector3.new(1.7, 0.36, 0.06), CFrame.new(0, 1.15, 0), Color3.fromRGB(42, 38, 36), Enum.Material.SmoothPlastic)
	p.CastShadow = false
	for _, face in ipairs({ Enum.NormalId.Front, Enum.NormalId.Back }) do
		local gui = Instance.new("SurfaceGui")
		gui.Name = "NameText"
		gui.Face = face
		gui.CanvasSize = Vector2.new(170, 36)
		gui.Parent = p
		local label = Instance.new("TextLabel")
		label.Size = UDim2.fromScale(1, 1)
		label.BackgroundTransparency = 1
		label.Font = Enum.Font.GothamBold
		label.TextSize = 30
		label.TextColor3 = Color3.fromRGB(255, 250, 238)
		label.TextStrokeColor3 = Color3.fromRGB(30, 26, 24)
		label.TextStrokeTransparency = 0.25
		label.Text = name
		label.Parent = gui
	end
end

local function dressHair(model: Model, head: BasePart, style: string, colour: Color3)
	if style == "none" then
		return
	end
	weld(model, head, "Hair", Vector3.new(1.15, 0.42, 1.15), CFrame.new(0, 0.55, 0.02), colour, Enum.Material.Fabric)
	if style == "short" then
		weld(model, head, "Hair back", Vector3.new(1.1, 0.5, 0.22), CFrame.new(0, 0.25, 0.55), colour, Enum.Material.Fabric)
	elseif style == "bun" then
		weld(model, head, "Hair bun", Vector3.new(0.5, 0.5, 0.5), CFrame.new(0, 0.72, 0.5), colour, Enum.Material.Fabric, Enum.PartType.Ball)
	elseif style == "braid" then
		weld(model, head, "Hair braid", Vector3.new(0.28, 0.85, 0.28), CFrame.new(0, -0.1, 0.58), colour, Enum.Material.Fabric)
	elseif style == "long" then
		weld(model, head, "Hair back", Vector3.new(1.1, 1.1, 0.26), CFrame.new(0, 0.02, 0.56), colour, Enum.Material.Fabric)
	end
end

local function dressHat(model: Model, head: BasePart, hat: string, colour: Color3)
	if hat == "cap" then
		weld(model, head, "Hat", Vector3.new(1.12, 0.3, 1.12), CFrame.new(0, 0.62, 0), colour, Enum.Material.Fabric)
		weld(model, head, "Hat peak", Vector3.new(1.05, 0.1, 0.5), CFrame.new(0, 0.5, -0.62), colour, Enum.Material.Fabric)
	elseif hat == "brim" then
		weld(model, head, "Hat", Vector3.new(1.1, 0.34, 1.1), CFrame.new(0, 0.66, 0), colour, Enum.Material.Fabric)
		weld(model, head, "Hat brim", Vector3.new(1.55, 0.09, 1.55), CFrame.new(0, 0.5, 0), colour, Enum.Material.Fabric)
	elseif hat == "straw" then
		weld(model, head, "Hat", Vector3.new(1.08, 0.3, 1.08), CFrame.new(0, 0.64, 0), colour, Enum.Material.Fabric)
		weld(model, head, "Hat brim", Vector3.new(1.75, 0.08, 1.75), CFrame.new(0, 0.5, 0), colour, Enum.Material.Fabric)
	elseif hat == "hood" then
		weld(model, head, "Hood", Vector3.new(1.35, 0.75, 1.35), CFrame.new(0, 0.5, 0.1), colour, Enum.Material.Fabric)
	end
end

-- cfg: id, name, role, skin, shirt, trousers, hair, hairStyle, hat, hatColour, accent,
--      height (0.85..1.15), width (0.9..1.1), lines { }
function People.build(cfg): Model?
	local desc = Instance.new("HumanoidDescription")
	desc.HeadColor = cfg.skin
	desc.TorsoColor = cfg.shirt
	desc.LeftArmColor = cfg.shirt
	desc.RightArmColor = cfg.shirt
	desc.LeftLegColor = cfg.trousers
	desc.RightLegColor = cfg.trousers
	desc.HeightScale = math.clamp(cfg.height or 1, 0.84, 1.16)
	desc.WidthScale = math.clamp(cfg.width or 1, 0.86, 1.14)
	desc.BodyTypeScale = cfg.body or 0
	desc.HeadScale = cfg.head or 1
	desc.DepthScale = 1
	desc.ProportionScale = 0

	local ok, model = pcall(function()
		return Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R15)
	end)
	if not ok or not model then
		warn("[People] rig failed for " .. tostring(cfg.id) .. ": " .. tostring(model))
		return nil
	end
	desc:Destroy()

	model.Name = "Person_" .. cfg.id
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	local head = model:FindFirstChild("Head")
	local torso = model:FindFirstChild("UpperTorso") or model:FindFirstChild("Torso")
	local root = model:FindFirstChild("HumanoidRootPart")

	-- hands and feet: skin and boot, so the body reads as a person in normal clothes
	for _, name in ipairs({ "LeftHand", "RightHand" }) do
		local p = model:FindFirstChild(name)
		if p then
			p.Color = cfg.skin
		end
	end
	for _, name in ipairs({ "LeftFoot", "RightFoot", "LeftLowerLeg", "RightLowerLeg" }) do
		local p = model:FindFirstChild(name)
		if p then
			p.Color = if name:find("Foot") then Color3.fromRGB(64, 50, 40) else cfg.trousers
		end
	end
	for _, name in ipairs({ "LeftLowerArm", "RightLowerArm" }) do
		local p = model:FindFirstChild(name)
		if p then
			p.Color = cfg.skin
		end
	end

	if head then
		faceOn(head, cfg.accent or cfg.shirt)
		nameTag(model, head, cfg.name or cfg.id)
		dressHair(model, head, cfg.hairStyle or "short", cfg.hair or Color3.fromRGB(60, 42, 32))
		dressHat(model, head, cfg.hat or "none", cfg.hatColour or Color3.fromRGB(90, 80, 70))
		-- the line, in a small board above the head, shown only when a player is close
		local bubble = board(model, head, "BubbleBoard", Vector3.new(2.3, 0.95, 0.08), CFrame.new(0, 2.05, -0.02), Color3.fromRGB(252, 248, 238), table.concat(cfg.lines or { "" }, "\n"), Color3.fromRGB(38, 32, 30), #(cfg.lines or { "" }))
		bubble.Transparency = 1
	end

	if torso then
		if cfg.role == "shop" then
			weld(model, torso, "Apron", Vector3.new(1.1, 1.2, 0.12), CFrame.new(0, -0.15, -0.62), Color3.fromRGB(120, 92, 64), Enum.Material.Fabric)
		elseif cfg.role == "forge" then
			local hand = model:FindFirstChild("RightHand")
			if hand then
				weld(model, hand, "Hammer handle", Vector3.new(0.14, 1.3, 0.14), CFrame.new(0, -0.5, -0.1), Color3.fromRGB(150, 110, 70), Enum.Material.Wood)
				weld(model, hand, "Hammer head", Vector3.new(0.55, 0.4, 0.3), CFrame.new(0, -1.1, -0.1), Color3.fromRGB(140, 146, 152), Enum.Material.Metal)
			end
		elseif cfg.role == "sweep" then
			local hand = model:FindFirstChild("RightHand")
			if hand then
				weld(model, hand, "Broom handle", Vector3.new(0.14, 2.6, 0.14), CFrame.new(0.1, -0.9, -0.3) * CFrame.Angles(math.rad(18), 0, math.rad(-10)), Color3.fromRGB(160, 120, 78), Enum.Material.Wood)
				weld(model, hand, "Broom head", Vector3.new(0.7, 0.22, 0.34), CFrame.new(0.5, -2.05, -0.75), Color3.fromRGB(206, 176, 112), Enum.Material.Fabric)
			end
		elseif cfg.role == "well" then
			local hand = model:FindFirstChild("LeftHand")
			if hand then
				weld(model, hand, "Lantern", Vector3.new(0.42, 0.55, 0.42), CFrame.new(0, -0.55, -0.15), Color3.fromRGB(255, 200, 120), Enum.Material.Neon)
			end
		elseif cfg.role == "sit" then
			-- a stool she sits on
			local stool = weld(model, root or torso, "Stool", Vector3.new(1.5, 0.9, 1.5), CFrame.new(0, -2.4, 0.2), Color3.fromRGB(150, 142, 128), Enum.Material.Slate)
			stool.CanCollide = false
		end
	end

	if humanoid then
		humanoid.MaxHealth = 1e6
		humanoid.Health = 1e6
		humanoid.BreakJointsOnDeath = false
		humanoid.DisplayName = cfg.name or cfg.id
		humanoid.NameDisplayDistance = 45
		humanoid.HealthDisplayDistance = 0
		humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.Viewer
		humanoid.WalkSpeed = 5
		humanoid.AutoRotate = true
		humanoid:SetStateEnabled(Enum.HumanoidStateType.Jumping, false)
		humanoid:SetStateEnabled(Enum.HumanoidStateType.FallingDown, false)
		humanoid:SetStateEnabled(Enum.HumanoidStateType.Ragdoll, false)
	end

	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") then
			d.CanQuery = false
			d.CanTouch = false
		end
	end

	model:SetAttribute("PersonId", cfg.id)
	model:SetAttribute("PersonName", cfg.name or cfg.id)
	model:SetAttribute("PersonRole", cfg.role or "idle")
	model:SetAttribute("PersonLine", table.concat(cfg.lines or { "" }, " / "))
	return model
end

------------------------------------------------------------------------------
-- animation and behaviour, one loop for everybody

local function tracks(model: Model)
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	local animator = humanoid and humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		return nil
	end
	local set = {}
	for key, id in pairs(People.ANIM) do
		local anim = Instance.new("Animation")
		anim.AnimationId = id
		local ok, track = pcall(function()
			return animator:LoadAnimation(anim)
		end)
		if ok and track then
			track.Looped = true
			track.Priority = if key == "idle" then Enum.AnimationPriority.Idle else Enum.AnimationPriority.Movement
			set[key] = track
		end
	end
	return set
end

local function play(model: Model, wanted: string)
	local entry
	for _, t in ipairs(tracked) do
		if t.model == model then
			entry = t
			break
		end
	end
	if not entry then
		return
	end
	if entry.current == wanted then
		return
	end
	for key, track in pairs(entry.tracks) do
		if key == wanted then
			track:Play(0.2)
		else
			track:Stop(0.2)
		end
	end
	entry.current = wanted
end

-- put the feet of a rig on the floor and face a direction
local function place(model: Model, floorCF: CFrame)
	local root = model:FindFirstChild("HumanoidRootPart")
	local foot = model:FindFirstChild("LeftFoot") or model:FindFirstChild("RightFoot")
	if not root or not foot then
		model:PivotTo(floorCF)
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
	local root = model:FindFirstChild("HumanoidRootPart")
	if root and root:IsA("BasePart") then
		root.Anchored = true
	end
	place(model, home)
	local entry = { model = model, home = home, tracks = tracks(model), current = nil, idle = true }
	table.insert(tracked, entry)
	play(model, "idle")
	return entry
end

function People.sit(model: Model, seat: CFrame)
	local entry = People.stand(model, seat)
	play(model, "sit")
	if entry then
		entry.current = "sit"
		entry.sitting = true
	end
	return entry
end

-- a person who walks a round loop with the standard walk animation
function People.walkLoop(model: Model, waypoints: { Vector3 }, speed: number?)
	if type(waypoints) ~= "table" or #waypoints < 2 then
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
	humanoid.WalkSpeed = rate
	place(model, CFrame.lookAt(waypoints[1], waypoints[2]))
	local entry = {
		model = model,
		tracks = tracks(model),
		current = nil,
		humanoid = humanoid,
		root = root,
		waypoints = waypoints,
		index = 2,
		moving = false,
	}
	table.insert(tracked, entry)
	play(model, "idle")
	humanoid:MoveTo(waypoints[entry.index])
	entry.moving = true
	return entry
end

-- the bubble boards, the look-at and the walkers, at 10 Hz
local clock = 0
RunService.Heartbeat:Connect(function(dt)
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
		local bubble = model:FindFirstChild("BubbleBoard")
		local nearest, best = nil, 1e9
		for _, player in ipairs(Players:GetPlayers()) do
			local ch = player.Character
			local hrp = ch and ch:FindFirstChild("HumanoidRootPart")
			if hrp then
				local d = (hrp.Position - model:GetPivot().Position).Magnitude
				if d < best then
					nearest, best = hrp.Position, d
				end
			end
		end
		if bubble then
			bubble.Transparency = if best < 11 then 0 else 1
		end

		if entry.humanoid and entry.waypoints then
			local target = entry.waypoints[entry.index]
			local gap = (entry.root.Position - target).Magnitude
			if gap < 4 then
				print(string.format("[People] %s reached waypoint %d at %.0f,%.0f,%.0f", model:GetAttribute("PersonName"), entry.index, target.X, target.Y, target.Z))
				entry.index = entry.index % #entry.waypoints + 1
				entry.humanoid:MoveTo(entry.waypoints[entry.index])
				entry.stuckFor = 0
			else
				local moving = entry.root.AssemblyLinearVelocity.Magnitude > 0.6
				-- a humanoid can give up a few studs short: nudge it back on the line
				if not moving then
					entry.stuckFor = (entry.stuckFor or 0) + 0.1
					if entry.stuckFor > 0.8 then
						entry.stuckFor = 0
						local dir = target - entry.root.Position
						local flat = Vector3.new(dir.X, 0, dir.Z)
						if flat.Magnitude > 0.1 then
							-- try a step three studs on, on the line to the waypoint
							entry.humanoid:MoveTo(entry.root.Position + flat.Unit * 3)
						end
						entry.nudges = (entry.nudges or 0) + 1
						if entry.nudges > 8 then
							-- eight nudges without a waypoint: step him onto the line
							entry.nudges = 0
							local here = entry.root.Position
							local step = Vector3.new(here.X + flat.Unit.X * 4, target.Y + 2.6, here.Z + flat.Unit.Z * 4)
							entry.root.CFrame = CFrame.new(step, Vector3.new(target.X, target.Y, target.Z))
							entry.humanoid:MoveTo(target)
						end
					end
				else
					entry.stuckFor = 0
				end
				play(model, if moving then "walk" else "idle")
			end
		elseif (model:GetAttribute("CheerUntil") or 0) > os.clock() then
			play(model, "cheer")
		elseif entry.sitting then
			-- nothing to do: the stock sit animation holds the pose
		elseif nearest and best < 12 and entry.home then
			local home = entry.home
			place(model, CFrame.lookAt(home.Position, Vector3.new(nearest.X, home.Position.Y, nearest.Z)))
		elseif entry.home then
			place(model, entry.home)
		end
	end
end)

People.tracked = tracked
return People
