--!strict
-- Roblox IKControl does the deformation. This module owns the safe foot target, the
-- 25-stud look cone and the smoothing so a player's legs do not snap through slopes and
-- the head does not swivel to someone behind the camera.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local IKMath = require(Shared:WaitForChild("IKMath"))

local player = Players.LocalPlayer

local CharacterIK = {}

local footTargets: { BasePart } = {}
local lookTarget: BasePart? = nil
local handTarget: BasePart? = nil
local controls: { IKControl } = {}
local connection: RBXScriptConnection? = nil
local currentLookWeight = 0
local currentFootWeight = 0
local currentHandWeight = 0
local characterConnection: RBXScriptConnection? = nil

local function make_target(name: string): BasePart
	local part = Instance.new("Part")
	part.Name = name
	part.Size = Vector3.new(0.24, 0.24, 0.24)
	part.Transparency = 1
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.Parent = workspace
	return part
end

local function clear()
	if connection then
		connection:Disconnect()
		connection = nil
	end
	for _, control in controls do
		control:Destroy()
	end
	controls = {}
	for _, target in footTargets do
		target:Destroy()
	end
	footTargets = {}
	if lookTarget then
		lookTarget:Destroy()
		lookTarget = nil
	end
	if handTarget then
		handTarget:Destroy()
		handTarget = nil
	end
	currentLookWeight = 0
	currentFootWeight = 0
	currentHandWeight = 0
end

local function make_control(humanoid: Humanoid, name: string, chainRoot: Instance, endEffector: Instance, target: BasePart, kind: Enum.IKControlType): IKControl?
	local ok, control = pcall(function()
		local item = Instance.new("IKControl")
		item.Name = name
		item.Type = kind
		item.ChainRoot = chainRoot
		item.EndEffector = endEffector
		item.Target = target
		item.Weight = 0
		item.SmoothTime = 0.12
		item.Parent = humanoid
		return item
	end)
	if ok and control then
		return control
	end
	return nil
end

local function setup(character: Model)
	clear()
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid or humanoid.RigType ~= Enum.HumanoidRigType.R15 then
		return
	end
	local leftUpper = character:FindFirstChild("LeftUpperLeg")
	local leftFoot = character:FindFirstChild("LeftFoot")
	local rightUpper = character:FindFirstChild("RightUpperLeg")
	local rightFoot = character:FindFirstChild("RightFoot")
	local upperTorso = character:FindFirstChild("UpperTorso")
	local head = character:FindFirstChild("Head")
	local rightUpperArm = character:FindFirstChild("RightUpperArm")
	local rightHand = character:FindFirstChild("RightHand")
	if not (leftUpper and leftFoot and rightUpper and rightFoot and upperTorso and head and rightUpperArm and rightHand) then
		return
	end
	local leftTarget = make_target("HiddenGemsLeftFootTarget")
	local rightTarget = make_target("HiddenGemsRightFootTarget")
	table.insert(footTargets, leftTarget)
	table.insert(footTargets, rightTarget)
	local left = make_control(humanoid, "HiddenGemsLeftFootIK", leftUpper, leftFoot, leftTarget, Enum.IKControlType.Position)
	local right = make_control(humanoid, "HiddenGemsRightFootIK", rightUpper, rightFoot, rightTarget, Enum.IKControlType.Position)
	if left then
		table.insert(controls, left)
	end
	if right then
		table.insert(controls, right)
	end
	lookTarget = make_target("HiddenGemsLookTarget")
	local look = make_control(humanoid, "HiddenGemsLookIK", upperTorso, head, lookTarget, Enum.IKControlType.LookAt)
	if look then
		table.insert(controls, look)
	end
	handTarget = make_target("HiddenGemsHandTarget")
	local hand = make_control(humanoid, "HiddenGemsHandIK", rightUpperArm, rightHand, handTarget, Enum.IKControlType.Position)
	if hand then
		table.insert(controls, hand)
	end
	if #controls == 0 then
		clear()
		return
	end

	local rayParams = RaycastParams.new()
	rayParams.FilterType = Enum.RaycastFilterType.Exclude
	rayParams.FilterDescendantsInstances = { character }
	rayParams.IgnoreWater = true
	local overlapParams = OverlapParams.new()
	overlapParams.FilterType = Enum.RaycastFilterType.Exclude
	overlapParams.FilterDescendantsInstances = { character }

	connection = RunService.Heartbeat:Connect(function(delta: number)
		local currentCharacter = player.Character
		if not currentCharacter or currentCharacter ~= character or not humanoid.Parent then
			return
		end
		local root = character:FindFirstChild("HumanoidRootPart")
		if not root or not root:IsA("BasePart") then
			return
		end
		local grounded = humanoid.FloorMaterial ~= Enum.Material.Air
		local desiredFoot = if grounded then 1 else 0
		currentFootWeight = IKMath.smooth_weight(currentFootWeight, desiredFoot, delta)
		for index, target in footTargets do
			local foot: BasePart = if index == 1 then (leftFoot :: BasePart) else (rightFoot :: BasePart)
			local origin = foot.Position + Vector3.new(0, 1.4, 0)
			local result = workspace:Raycast(origin, Vector3.new(0, -5, 0), rayParams)
			if result then
				target.Position = Vector3.new(foot.Position.X, IKMath.clamp_foot(root.Position.Y, result.Position.Y, 0.55, 2.2), foot.Position.Z)
			else
				target.Position = foot.Position
			end
		end
		if left then
			left.Weight = currentFootWeight
		end
		if right then
			right.Weight = currentFootWeight
		end

		-- Hand IK: grip the tool that is equipped, the steering wheel while seated, or
		-- the nearest lift switch. The target is server/world geometry, never a client
		-- reward; only the arm pose is local.
		local desiredHand = 0
		local handPosition: Vector3? = nil
		local seat = humanoid.SeatPart
		if seat and seat:IsA("VehicleSeat") then
			handPosition = (seat.CFrame * CFrame.new(0, 0.7, 1.2)).Position
			desiredHand = 0.62
		else
			local tool = character:FindFirstChildOfClass("Tool")
			if tool then
				handPosition = rightHand.Position + root.CFrame.LookVector * 0.35 - root.CFrame.UpVector * 0.08
				desiredHand = 0.34
			else
				local near = workspace:GetPartBoundsInRadius(root.Position, 9, overlapParams)
				for _, item in near do
					if item:GetAttribute("DeepLiftFrom") ~= nil or item.Name == "SurfaceReturnMarker" then
						handPosition = item.Position
						desiredHand = 0.5
						break
					end
				end
			end
		end
		if handTarget then
			if handPosition then
				handTarget.Position = handPosition
			else
				handTarget.Position = rightHand.Position
			end
		end
		if hand then
			currentHandWeight = math.min(0.75, IKMath.smooth_weight(currentHandWeight, desiredHand, delta))
			hand.Weight = currentHandWeight
		end

		-- Look-at only at a party member inside a 25-stud, 75-degree cone. Player
		-- characters are the only targets: no NPCs, no gem markers, no infinite scan.
		local desiredLook = 0
		local bestDistance = 25
		local bestPosition: Vector3? = nil
		local origin = root.Position + Vector3.new(0, 1.2, 0)
		local facing = root.CFrame.LookVector
		for _, other in Players:GetPlayers() do
			if other ~= player and other.Character then
				local otherRoot = other.Character:FindFirstChild("HumanoidRootPart")
				if otherRoot and otherRoot:IsA("BasePart") then
					local offset = otherRoot.Position - origin
					local distance = offset.Magnitude
					local dot = if distance > 0.01 then facing:Dot(offset.Unit) else 1
					if IKMath.within_cone(distance, 25, dot, 75) and distance < bestDistance then
						bestDistance = distance
						bestPosition = otherRoot.Position + Vector3.new(0, 1.2, 0)
					end
				end
			end
		end
		if bestPosition then
			desiredLook = 1
			if lookTarget then
				lookTarget.Position = bestPosition
			end
		end
		-- 0.98 rather than 1: at full weight a look target passing behind the neck can twist
		-- the whole upper torso instead of just the head (Roblox IKControl guidance).
		currentLookWeight = math.min(0.98, IKMath.smooth_weight(currentLookWeight, desiredLook, delta))
		for _, control in controls do
			if control.Type == Enum.IKControlType.LookAt then
				control.Weight = currentLookWeight
			end
		end
	end)
end

function CharacterIK.start()
	if player.Character then
		setup(player.Character)
	end
	characterConnection = player.CharacterAdded:Connect(setup)
end

function CharacterIK.stop()
	if characterConnection then
		characterConnection:Disconnect()
		characterConnection = nil
	end
	clear()
end

return CharacterIK
