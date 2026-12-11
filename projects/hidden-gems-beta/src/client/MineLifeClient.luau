-- StarterPlayerScripts/BetaClient/MineLifeClient
-- The small health bar in the bottom left, and the swing. The server owns damage, the health
-- value and the Shards; this file only draws the bar and sends the swing.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local gui = Instance.new("ScreenGui")
gui.Name = "MineLifeHud"
gui.ResetOnSpawn = false
gui.Parent = playerGui

local function corner(parent, radius)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, radius)
	c.Parent = parent
end

local bar = Instance.new("Frame")
bar.Name = "HealthBar"
bar.AnchorPoint = Vector2.new(0, 1)
bar.Position = UDim2.new(0, 16, 1, -92)
bar.Size = UDim2.fromOffset(250, 42)
bar.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
bar.BackgroundTransparency = 0.12
bar.BorderSizePixel = 0
bar.Parent = gui
corner(bar, 10)

local frame = Instance.new("Frame")
frame.Name = "Track"
frame.Position = UDim2.fromOffset(40, 12)
frame.Size = UDim2.fromOffset(196, 20)
frame.BackgroundColor3 = Color3.fromRGB(46, 48, 58)
frame.BorderSizePixel = 0
frame.Parent = bar
corner(frame, 8)

local fill = Instance.new("Frame")
fill.Name = "Fill"
fill.Size = UDim2.fromScale(1, 1)
fill.BackgroundColor3 = Color3.fromRGB(140, 226, 152)
fill.BorderSizePixel = 0
fill.Parent = frame
corner(fill, 8)

local hpText = Instance.new("TextLabel")
hpText.Name = "Value"
hpText.AnchorPoint = Vector2.new(1, 0.5)
hpText.Position = UDim2.new(1, -6, 0.5, 0)
hpText.Size = UDim2.fromOffset(70, 20)
hpText.BackgroundTransparency = 1
hpText.Font = Enum.Font.GothamBold
hpText.TextSize = 18
hpText.TextXAlignment = Enum.TextXAlignment.Right
hpText.TextColor3 = Color3.fromRGB(24, 26, 32)
hpText.Text = "100"
hpText.Parent = frame

-- a drawn heart, so the bar reads without a word
local heart = Instance.new("Frame")
heart.Name = "Heart"
heart.Position = UDim2.fromOffset(10, 11)
heart.Size = UDim2.fromOffset(22, 20)
heart.BackgroundTransparency = 1
heart.Parent = bar
local lid = Instance.new("Frame")
lid.Position = UDim2.fromOffset(4, 1)
lid.Size = UDim2.fromOffset(6, 6)
lid.BackgroundColor3 = Color3.fromRGB(242, 126, 110)
lid.BorderSizePixel = 0
lid.Parent = heart
corner(lid, 100)
local rid = Instance.new("Frame")
rid.Position = UDim2.fromOffset(12, 1)
rid.Size = UDim2.fromOffset(6, 6)
rid.BackgroundColor3 = Color3.fromRGB(242, 126, 110)
rid.BorderSizePixel = 0
rid.Parent = heart
corner(rid, 100)
local body = Instance.new("Frame")
body.Position = UDim2.fromOffset(4, 4)
body.Size = UDim2.fromOffset(14, 13)
body.Rotation = 45
body.BackgroundColor3 = Color3.fromRGB(242, 126, 110)
body.BorderSizePixel = 0
body.Parent = heart
corner(body, 3)

local function healthColor(h: number): Color3
	if h > 60 then
		return Color3.fromRGB(140, 226, 152)
	elseif h > 30 then
		return Color3.fromRGB(252, 214, 118)
	end
	return Color3.fromRGB(242, 126, 110)
end

local lastShown = 100
RunService.RenderStepped:Connect(function()
	local h = player:GetAttribute("Mine_Health")
	if type(h) ~= "number" then h = 100 end
	h = math.clamp(h, 0, 100)
	if math.abs(h - lastShown) > 0.01 then
		lastShown = h
		fill:TweenSize(UDim2.fromScale(h / 100, 1), Enum.EasingDirection.Out, Enum.EasingStyle.Quad, 0.18, true)
		fill.BackgroundColor3 = healthColor(h)
		hpText.Text = tostring(math.floor(h + 0.5))
	end
end)

-- A button, so the swing has a trigger that works with a mouse, a finger and a gamepad.
local swingButton = Instance.new("TextButton")
swingButton.Name = "Swing"
swingButton.AnchorPoint = Vector2.new(1, 1)
swingButton.Position = UDim2.new(1, -16, 1, -92)
swingButton.Size = UDim2.fromOffset(118, 56)
swingButton.BackgroundColor3 = Color3.fromRGB(242, 126, 110)
swingButton.Text = "SWING"
swingButton.Font = Enum.Font.GothamBlack
swingButton.TextSize = 20
swingButton.TextColor3 = Color3.fromRGB(40, 22, 20)
swingButton.AutoButtonColor = true
swingButton.Parent = gui
corner(swingButton, 12)

-- The swing. The arc is drawn on this client only; the hit and the damage are on the server.
local remotes = ReplicatedStorage:WaitForChild("MineLifeRemotes", 30)
local canSwing = true
local function arc()
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not root then return end
	local wedge = Instance.new("Part")
	wedge.Name = "SwingArc"
	wedge.Size = Vector3.new(7, 0.25, 3)
	wedge.Shape = Enum.PartType.Cylinder
	wedge.CFrame = CFrame.new(root.Position + root.CFrame.LookVector * 5 + Vector3.new(0, 1, 0)) * CFrame.Angles(0, 0, math.rad(90))
	wedge.Color = Color3.fromRGB(252, 214, 118)
	wedge.Material = Enum.Material.Neon
	wedge.Transparency = 0.45
	wedge.Anchored = true
	wedge.CanCollide = false
	wedge.CanQuery = false
	wedge.Parent = workspace
	TweenService:Create(wedge, TweenInfo.new(0.22), { Transparency = 1, Size = Vector3.new(9, 0.25, 4) }):Play()
	task.delay(0.24, function()
		wedge:Destroy()
	end)
end

-- tool feel: the trail takes the pickaxe tier colour, and a better pick swings faster
local TOOL_TRAIL = {
	Color3.fromRGB(228, 178, 106),
	Color3.fromRGB(138, 206, 120),
	Color3.fromRGB(78, 224, 230),
	Color3.fromRGB(176, 132, 242),
	Color3.fromRGB(255, 255, 255),
}
local TOOL_GAP = { 0.62, 0.52, 0.44, 0.38, 0.32 }

local function pickTier(): number
	local p = player:GetAttribute("BETA_Pick")
	if type(p) ~= "number" then
		return 1
	end
	return math.clamp(math.floor(p), 1, 5)
end

-- a real third person swing: wind up, meet the seam, follow through
local function swingArm(breaking: boolean, trail: Color3)
	local ch = player.Character
	local arm = ch and (ch:FindFirstChild("RightUpperArm") or ch:FindFirstChild("Right Arm"))
	local joint = arm and (arm:FindFirstChild("RightShoulder") or arm:FindFirstChild("Motor6D"))
	if not joint or not joint:IsA("Motor6D") or joint.Name ~= "RightShoulder" then
		return
	end
	local base = joint.C0
	local windUp = base * CFrame.Angles(math.rad(-95), math.rad(12), math.rad(-18))
	local strike = base * CFrame.Angles(math.rad(55), math.rad(-8), math.rad(10))
	task.spawn(function()
		joint.C0 = base
		task.wait(0.01)
		joint.C0 = windUp
		task.wait(0.09)
		joint.C0 = strike
		if breaking then
			task.wait(0.06)
		end
		task.wait(0.12)
		joint.C0 = base
	end)
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if root then
		local trailPart = Instance.new("Part")
		trailPart.Name = "SwingTrail"
		trailPart.Size = Vector3.new(0.2, 1.2, 6)
		trailPart.CFrame = (root :: BasePart).CFrame * CFrame.new(0.8, 0.5, -3.4)
		trailPart.Color = if breaking then Color3.fromRGB(255, 255, 255) else trail
		trailPart.Material = Enum.Material.Neon
		trailPart.Transparency = 0.18
		trailPart.Anchored = true
		trailPart.CanCollide = false
		trailPart.CanQuery = false
		trailPart.Parent = workspace
		TweenService:Create(trailPart, TweenInfo.new(0.42), { Transparency = 1, Size = Vector3.new(0.1, 2.2, 7.4) }):Play()
		task.delay(0.55, function()
			trailPart:Destroy()
		end)
	end
end

local function swing()
	if not canSwing then return end
	local ch = player.Character
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	if not hum or hum.Health <= 0 then return end
	canSwing = false
	local tier = pickTier()
	local trail = TOOL_TRAIL[tier]
	local camera = workspace.CurrentCamera
	local aim = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)
	if remotes then
		local ev = remotes:FindFirstChild("Swing")
		if ev then
			ev:FireServer(aim)
		end
	end
	swingArm(false, trail)
	task.delay(TOOL_GAP[tier], function()
		canSwing = true
	end)
end

if remotes then
	local impact = remotes:WaitForChild("Impact", 20)
	if impact then
		impact.OnClientEvent:Connect(function(_at, _tier, trail, breaking)
			if breaking then
				-- 60 ms of hit-stop on the breaking blow, no camera movement
				swingArm(true, Color3.fromRGB(255, 255, 255))
			end
		end)
	end
	local pop = remotes:WaitForChild("CorePop", 20)
	if pop then
		pop.OnClientEvent:Connect(function(at, rank)
			local flash = Instance.new("Part")
			flash.Shape = Enum.PartType.Ball
			flash.Size = Vector3.new(2, 2, 2)
			flash.CFrame = CFrame.new(at)
			flash.Color = rank
			flash.Material = Enum.Material.Neon
			flash.Transparency = 0.2
			flash.Anchored = true
			flash.CanCollide = false
			flash.CanQuery = false
			flash.Parent = workspace
			TweenService:Create(flash, TweenInfo.new(0.5), { Transparency = 1, Size = Vector3.new(7, 7, 7) }):Play()
			task.delay(0.6, function()
				flash:Destroy()
			end)
		end)
	end
	local pickup = remotes:WaitForChild("Pickup", 20)
	if pickup then
		pickup.OnClientEvent:Connect(function(rank, tier)
			print("[Mining] picked up the " .. tostring(tier) .. " core")
			local hint = Instance.new("TextLabel")
			hint.AnchorPoint = Vector2.new(0.5, 0.5)
			hint.Position = UDim2.fromScale(0.5, 0.58)
			hint.Size = UDim2.fromOffset(360, 44)
			hint.BackgroundTransparency = 1
			hint.Font = Enum.Font.GothamBlack
			hint.TextSize = 20
			hint.TextColor3 = rank
			hint.Text = "CORE COLLECTED"
			hint.Parent = gui
			hint.TextTransparency = 0
			TweenService:Create(hint, TweenInfo.new(0.9), { TextTransparency = 1, Position = UDim2.fromScale(0.5, 0.5) }):Play()
			task.delay(1, function()
				hint:Destroy()
			end)
		end)
	end
end

-- The mine has its own mood: haze up, brightness down, warmer ambient below y -20.
local Lighting = game:GetService("Lighting")
local atmo = Lighting:WaitForChild("GemGradeAir", 20)
local inMine = false
task.spawn(function()
	while gui.Parent do
		local ch = player.Character
		local root = ch and ch:FindFirstChild("HumanoidRootPart")
		local y = if root then (root :: BasePart).Position.Y else 0
		local want = y < -20
		if want ~= inMine and atmo then
			inMine = want
			local goal = if want
				then { haze = 0.95, density = 0.34, brightness = 0.85, ambient = Color3.fromRGB(64, 50, 46) }
				else { haze = 0.45, density = 0.18, brightness = 1.5, ambient = Color3.fromRGB(44, 36, 36) }
			for i = 1, 8 do
				atmo.Haze = atmo.Haze + (goal.haze - atmo.Haze) * 0.4
				atmo.Density = atmo.Density + (goal.density - atmo.Density) * 0.4
				Lighting.Brightness = Lighting.Brightness + (goal.brightness - Lighting.Brightness) * 0.4
				Lighting.Ambient = Lighting.Ambient:Lerp(goal.ambient, 0.4)
				task.wait(0.05)
			end
		end
		task.wait(0.3)
	end
end)

swingButton.MouseButton1Click:Connect(function()
	swing()
end)

UserInputService.InputBegan:Connect(function(input, processed)
	if processed then return end
	if input.UserInputType == Enum.UserInputType.MouseButton1
		or input.UserInputType == Enum.UserInputType.Touch
		or input.KeyCode == Enum.KeyCode.F then
		swing()
	end
end)

return "MineLifeClient ready"
