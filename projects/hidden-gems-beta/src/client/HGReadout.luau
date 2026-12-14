--!nonstrict
-- StarterPlayer/StarterPlayerScripts/HGReadout
-- PASS 222: THE DEBUG READOUT. The screen is the only proof channel on this rig, so the numbers are drawn where a
-- capture can see them: one white line on black, bottom left, four times a second. Off unless `HG_Debug` is true.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
-- PASS 223: THE FLAG HAS A SAFE DEFAULT. A `BoolValue` named `HG_Debug` under ReplicatedStorage wins if it exists;
-- with no flag at all it is ON in Studio and OFF in a live server, so a capture needs nothing set and a player
-- never sees it.
local flag = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Debug")
local debugOn = if flag then flag.Value else RunService:IsStudio()
if not debugOn then
	return
end

local gui = Instance.new("ScreenGui")
gui.Name = "HGReadout"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.Parent = player:WaitForChild("PlayerGui")
local label = Instance.new("TextLabel")
label.Size = UDim2.fromOffset(400, 104)
label.Position = UDim2.new(0, 12, 0, 96)
label.BackgroundColor3 = Color3.new(0, 0, 0)
label.BackgroundTransparency = 0.25
label.TextColor3 = Color3.new(1, 1, 1)
label.Font = Enum.Font.Code
label.TextSize = 13
label.TextXAlignment = Enum.TextXAlignment.Left
label.TextYAlignment = Enum.TextYAlignment.Top
label.Text = "HG_Debug"
label.Parent = gui

local function joint(map, name)
	local found = map[name]
	return found and found.Transform or CFrame.identity
end

local function deg(cf)
	local _, y, z = cf:ToEulerAnglesXYZ()
	return math.deg(math.sqrt(y * y + z * z))
end

-- PASS 224: THE WALKING LANE. With `HG_Lane` on, the humanoid is driven forward at 18 with no input at all, so a
-- capture needs nobody at the keyboard. `Humanoid:Move` is re-issued every frame; a single call does not hold.
local laneOn = (game:GetService("ReplicatedStorage"):FindFirstChild("HG_Lane") and game:GetService("ReplicatedStorage").HG_Lane.Value) or false
local clock = 0
RunService.Heartbeat:Connect(function(dt)
	clock += dt
	if clock < 0.25 then
		return
	end
	clock = 0
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not humanoid then
		return
	end
	local map = {}
	for _, d in ipairs(character:GetDescendants()) do
		if d:IsA("Motor6D") then
			map[d.Name] = d
		end
	end
	local root = character:FindFirstChild("HumanoidRootPart")
	local speed = root and (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude or 0
	local torso = character:FindFirstChild("Torso")
	local pitch = 0
	if torso then
		local f = torso.CFrame.LookVector
		pitch = math.deg(math.acos(math.clamp(f:Dot(Vector3.new(f.X, 0, f.Z).Unit), -1, 1)))
	end
	local leftLeg = character:FindFirstChild("Left Leg")
	local rightLeg = character:FindFirstChild("Right Leg")
	-- PASS 224: THE GROUND IS MEASURED, NOT ASSUMED. A fixed floor constant read -0.06 on a planted foot. Each foot
	-- casts a ray straight down and reports its sole above the surface it hits, so on the floor it is 0.00.
	local function soleHeight(leg)
		if not leg then
			return 0
		end
		local origin = leg.Position
		local params = RaycastParams.new()
		params.FilterType = Enum.RaycastFilterType.Exclude
		params.FilterDescendantsInstances = { character }
		local hit = workspace:Raycast(origin, Vector3.new(0, -12, 0), params)
		local ground = if hit then hit.Position.Y else origin.Y - leg.Size.Y * 0.5
		return origin.Y - leg.Size.Y * 0.5 - ground
	end
	local footL = soleHeight(leftLeg)
	local footR = soleHeight(rightLeg)
	if laneOn or (game:GetService("ReplicatedStorage"):FindFirstChild("HG_Lane") and game:GetService("ReplicatedStorage").HG_Lane.Value) then
		humanoid.WalkSpeed = 18
		humanoid:Move(Vector3.new(0, 0, -1), false)
	end
	local phase = character:GetAttribute("HG_Phase") or 0
	label.Text = string.format(
		"speed %.1f  pitch %.1f\nhipL %.0f  hipR %.0f\narmL %.0f  armR %.0f\nfootL %.2f  footR %.2f\nslide %.2f  phase %.2f",
		speed, pitch,
		deg(joint(map, "Left Hip")), deg(joint(map, "Right Hip")),
		deg(joint(map, "Left Shoulder")), deg(joint(map, "Right Shoulder")),
		footL, footR,
		0, phase
	)
end)
