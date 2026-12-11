--!nonstrict
-- StarterPlayerScripts/BetaClient/PickaxeClient
-- Pass 91: a real pickaxe in the hand, in third person, at two tiers. It is welded to the right hand, so the
-- arm swing that meets the seam carries it. With no pickaxe there is no model and one plain line of text.

local Players = game:GetService("Players")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")

local hud = Instance.new("ScreenGui")
hud.Name = "HG_Pick"
hud.ResetOnSpawn = false
hud.IgnoreGuiInset = true
hud.DisplayOrder = 7
hud.Parent = gui

local notice = Instance.new("TextLabel")
notice.Name = "NoPick"
notice.AnchorPoint = Vector2.new(0.5, 1)
notice.Position = UDim2.new(0.5, 0, 1, -96)
notice.Size = UDim2.fromOffset(260, 30)
notice.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
notice.BackgroundTransparency = 0.15
notice.Font = Enum.Font.GothamBold
notice.TextSize = 15
notice.TextColor3 = Color3.fromRGB(246, 240, 230)
notice.Text = "No pickaxe equipped"
notice.Visible = false
notice.Parent = hud
local nc = Instance.new("UICorner")
nc.CornerRadius = UDim.new(0, 8)
nc.Parent = notice

-- tier looks: 1 timber (ash handle, dull stone head, leather collar), 2 dark (dark ash, iron head, pale edge)
local LOOK = {
	[1] = {
		handle = Color3.fromRGB(120, 88, 54),
		head = Color3.fromRGB(126, 122, 116),
		edge = Color3.fromRGB(168, 164, 156),
		collar = Color3.fromRGB(74, 52, 32),
	},
	[4] = {
		handle = Color3.fromRGB(62, 46, 34),
		head = Color3.fromRGB(58, 62, 70),
		edge = Color3.fromRGB(186, 206, 214),
		collar = Color3.fromRGB(96, 74, 40),
	},
}

local current = nil

local function tierNow(): number
	local t = player:GetAttribute("BETA_Pick")
	if type(t) ~= "number" or t < 1 then
		return 0
	end
	return t
end

local function lookFor(tier)
	if LOOK[tier] then
		return LOOK[tier]
	end
	if tier >= 4 then
		return LOOK[4]
	end
	return LOOK[1]
end

local function part(name, size, colour, material)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Material = material or Enum.Material.Wood
	p.Color = colour
	p.Anchored = false
	p.CanCollide = false
	p.CanQuery = false
	p.Massless = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	return p
end

local function weld(a, b)
	local w = Instance.new("WeldConstraint")
	w.Part0 = a
	w.Part1 = b
	w.Parent = a
	return w
end

local function clear()
	if current then
		current:Destroy()
		current = nil
	end
end

local function build(char, tier)
	clear()
	local hand = char:FindFirstChild("RightHand") or char:FindFirstChild("Right Arm")
	if not hand then
		return false
	end
	local look = lookFor(tier)
	local model = Instance.new("Model")
	model.Name = "HG_Pickaxe"

	local handle = part("Handle", Vector3.new(0.24, 2.5, 0.24), look.handle, Enum.Material.Wood)
	handle.CFrame = (hand :: BasePart).CFrame * CFrame.new(0, -0.9, -0.15) * CFrame.Angles(math.rad(-8), 0, math.rad(6))
	handle.Parent = model

	local collar = part("Collar", Vector3.new(0.34, 0.3, 0.34), look.collar, Enum.Material.Fabric)
	collar.CFrame = handle.CFrame * CFrame.new(0, 0.95, 0)
	collar.Parent = model

	local head = part("Head", Vector3.new(1.75, 0.34, 0.4), look.head, Enum.Material.Slate)
	head.CFrame = handle.CFrame * CFrame.new(0, 1.22, 0) * CFrame.Angles(0, 0, math.rad(-4))
	head.Parent = model

	local edgeLeft = part("EdgeL", Vector3.new(0.34, 0.2, 0.44), look.edge, Enum.Material.Metal)
	edgeLeft.CFrame = head.CFrame * CFrame.new(-0.72, 0, 0)
	edgeLeft.Parent = model

	local edgeRight = part("EdgeR", Vector3.new(0.3, 0.2, 0.44), look.edge, Enum.Material.Metal)
	edgeRight.CFrame = head.CFrame * CFrame.new(0.74, -0.02, 0)
	edgeRight.Parent = model

	for _, p in ipairs(model:GetChildren()) do
		if p:IsA("BasePart") then
			p.Parent = char
			weld(p, hand)
		end
	end
	model.Parent = char
	current = model

	notice.Visible = false
	print(string.format("[Pick] tier %d in hand: handle, collar, head, two edges, %d parts, welded to %s",
		tier, #model:GetChildren(), hand.Name))
	return true
end

local function refresh()
	local char = player.Character
	if not char or not char:FindFirstChildOfClass("Humanoid") then
		return
	end
	local tier = tierNow()
	if tier <= 0 then
		clear()
		notice.Visible = true
		print("[Pick] no pickaxe equipped: no model, one line of text")
		return
	end
	-- Pass 109: a real Tool named HG_Pickaxe owns the model now (handle part, grip, welded head). The welded
	-- client copy would sit on top of it, so it stays off while the Tool is there.
	local tool = char:FindFirstChild("HG_Pickaxe")
	if tool and tool:IsA("Tool") then
		clear()
		notice.Visible = false
		print(string.format("[Pick] tier %d carried by the real Tool %s, welded copy off", tier, tool.Name))
		return
	end
	build(char, tier)
end

player.CharacterAdded:Connect(function()
	task.wait(1)
	refresh()
end)
player:GetAttributeChangedSignal("BETA_Pick"):Connect(refresh)
task.wait(1.5)
refresh()
task.spawn(function()
	while true do
		task.wait(2)
		if current and current.Parent ~= player.Character then
			refresh()
		end
	end
end)

return "PickaxeClient ready"
