--!strict
-- Client entry point. Presentation only: the server decides every reward.
-- Builds the HUD in code so the place needs no imported UI assets.

local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local Debris = game:GetService("Debris")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local GOLD = Color3.fromRGB(255, 214, 110)
local CYAN = Color3.fromRGB(70, 220, 255)
local MUTED = Color3.fromRGB(150, 175, 190)
local WHITE = Color3.fromRGB(238, 244, 248)
local PANEL = Color3.fromRGB(12, 16, 28)

local gui = Instance.new("ScreenGui")
gui.Name = "HiddenGemsHUD"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.DisplayOrder = 10
gui.Parent = playerGui

local function make_label(
	parent: Instance,
	text: string,
	position: UDim2,
	size: UDim2,
	color: Color3,
	textSize: number,
	font: Enum.Font
): TextLabel
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Position = position
	label.Size = size
	label.Font = font
	label.Text = text
	label.TextColor3 = color
	label.TextSize = textSize
	label.TextXAlignment = Enum.TextXAlignment.Left
	label.TextYAlignment = Enum.TextYAlignment.Top
	label.Parent = parent
	return label
end

local panel = Instance.new("Frame")
panel.Name = "Stats"
panel.Position = UDim2.fromOffset(24, 24)
panel.Size = UDim2.fromOffset(300, 168)
panel.BackgroundColor3 = PANEL
panel.BackgroundTransparency = 0.08
panel.BorderSizePixel = 0
panel.Parent = gui

local corner = Instance.new("UICorner")
corner.CornerRadius = UDim.new(0, 14)
corner.Parent = panel

local stroke = Instance.new("UIStroke")
stroke.Color = CYAN
stroke.Transparency = 0.55
stroke.Thickness = 1.5
stroke.Parent = panel

local accent = Instance.new("Frame")
accent.Position = UDim2.fromOffset(0, 14)
accent.Size = UDim2.fromOffset(4, 140)
accent.BackgroundColor3 = CYAN
accent.BorderSizePixel = 0
accent.Parent = panel

local accentCorner = Instance.new("UICorner")
accentCorner.CornerRadius = UDim.new(0, 2)
accentCorner.Parent = accent

make_label(panel, "HIDDEN GEMS", UDim2.fromOffset(22, 12), UDim2.fromOffset(250, 24), GOLD, 20, Enum.Font.GothamBold)
local gemsValue = make_label(panel, "0", UDim2.fromOffset(22, 38), UDim2.fromOffset(120, 44), WHITE, 34, Enum.Font.GothamBold)
make_label(panel, "GEMS", UDim2.fromOffset(24, 82), UDim2.fromOffset(110, 16), MUTED, 11, Enum.Font.Gotham)

local powerValue = make_label(panel, "1.00x", UDim2.fromOffset(158, 44), UDim2.fromOffset(120, 30), CYAN, 22, Enum.Font.GothamBold)
make_label(panel, "POWER", UDim2.fromOffset(160, 72), UDim2.fromOffset(110, 16), MUTED, 11, Enum.Font.Gotham)

local pickaxeLabel = make_label(panel, "PICKAXE Lv 1", UDim2.fromOffset(22, 106), UDim2.fromOffset(150, 18), WHITE, 13, Enum.Font.GothamMedium)
local collectionLabel = make_label(panel, "COLLECTION 0/4", UDim2.fromOffset(178, 106), UDim2.fromOffset(106, 18), MUTED, 12, Enum.Font.GothamMedium)
local equippedLabel = make_label(panel, "Equipped: none", UDim2.fromOffset(22, 130), UDim2.fromOffset(260, 18), GOLD, 13, Enum.Font.Gotham)

local hint = Instance.new("Frame")
hint.Name = "Hint"
hint.AnchorPoint = Vector2.new(0.5, 1)
hint.Position = UDim2.new(0.5, 0, 1, -24)
hint.Size = UDim2.fromOffset(470, 40)
hint.BackgroundColor3 = PANEL
hint.BackgroundTransparency = 0.15
hint.BorderSizePixel = 0
hint.Parent = gui

local hintCorner = Instance.new("UICorner")
hintCorner.CornerRadius = UDim.new(0, 10)
hintCorner.Parent = hint

local hintLabel = make_label(
	hint,
	"Hold E at a glowing vein · Upgrade at the pickaxe pad",
	UDim2.fromOffset(0, 10),
	UDim2.fromScale(1, 20),
	WHITE,
	13,
	Enum.Font.Gotham
)
hintLabel.TextXAlignment = Enum.TextXAlignment.Center

local toastSerial = 0

local function show_toast(message: string)
	toastSerial += 1
	local serial = toastSerial

	local toast = Instance.new("Frame")
	toast.AnchorPoint = Vector2.new(0.5, 0)
	toast.Position = UDim2.new(0.5, 0, 0, 74)
	toast.Size = UDim2.fromOffset(520, 52)
	toast.BackgroundColor3 = PANEL
	toast.BackgroundTransparency = 0.06
	toast.BorderSizePixel = 0
	toast.Parent = gui

	local toastCorner = Instance.new("UICorner")
	toastCorner.CornerRadius = UDim.new(0, 12)
	toastCorner.Parent = toast

	local toastStroke = Instance.new("UIStroke")
	toastStroke.Color = GOLD
	toastStroke.Transparency = 0.3
	toastStroke.Parent = toast

	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Position = UDim2.fromOffset(16, 0)
	label.Size = UDim2.new(1, -32, 1, 0)
	label.Font = Enum.Font.GothamBold
	label.Text = message
	label.TextColor3 = GOLD
	label.TextSize = 16
	label.TextWrapped = true
	label.TextXAlignment = Enum.TextXAlignment.Center
	label.Parent = toast

	TweenService:Create(
		toast,
		TweenInfo.new(0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
		{ Position = UDim2.new(0.5, 0, 0, 96) }
	):Play()

	task.delay(2.6, function()
		if serial ~= toastSerial then
			Debris:AddItem(toast, 0.01)
			return
		end
		local fade = TweenService:Create(
			toast,
			TweenInfo.new(0.35, Enum.EasingStyle.Quad, Enum.EasingDirection.In),
			{ BackgroundTransparency = 1, Position = UDim2.new(0.5, 0, 0, 74) }
		)
		fade:Play()
		label.TextTransparency = 1
		toastStroke.Transparency = 1
		fade.Completed:Connect(function()
			toast:Destroy()
		end)
	end)
end

local function number_attribute(name: string, fallback: number): number
	local value = player:GetAttribute(name)
	if typeof(value) == "number" then
		return value
	end
	return fallback
end

local function string_attribute(name: string, fallback: string): string
	local value = player:GetAttribute(name)
	if typeof(value) == "string" then
		return value
	end
	return fallback
end

local function refresh()
	gemsValue.Text = tostring(number_attribute("Gems", 0))
	powerValue.Text = string.format("%.2fx", number_attribute("Power", 1))
	pickaxeLabel.Text = "PICKAXE Lv " .. tostring(number_attribute("Pickaxe", 1))
	collectionLabel.Text = string.format("COLLECTION %d/4", number_attribute("Collection", 0))
	equippedLabel.Text = "Equipped: " .. string_attribute("Equipped", "none")
end

for _, name in { "Gems", "Power", "Pickaxe", "Collection", "Equipped" } do
	player:GetAttributeChangedSignal(name):Connect(refresh)
end

player:GetAttributeChangedSignal("LastFindSeq"):Connect(function()
	local message = player:GetAttribute("LastFind")
	if typeof(message) == "string" then
		show_toast(message)
	end
end)

refresh()

task.delay(1, function()
	if number_attribute("Collection", 0) == 0 then
		show_toast("Hold E at a glowing vein to find your first gem")
	end
end)
