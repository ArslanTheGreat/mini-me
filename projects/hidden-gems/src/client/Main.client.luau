--!strict
-- Client entry point. Presentation only: the server decides every reward.
-- Builds the HUD in code so the place needs no imported UI assets.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mining = require(Shared:WaitForChild("Mining"))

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
-- Respect the Roblox topbar and device safe area instead of drawing underneath it.
gui.IgnoreGuiInset = false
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
panel.Size = UDim2.fromOffset(300, 198)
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
accent.Size = UDim2.fromOffset(4, 170)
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
local equippedLabel = make_label(panel, "Equipped: none", UDim2.fromOffset(22, 128), UDim2.fromOffset(260, 18), GOLD, 13, Enum.Font.Gotham)
make_label(panel, "GEMS FOUND", UDim2.fromOffset(22, 148), UDim2.fromOffset(120, 14), MUTED, 10, Enum.Font.Gotham)

local collectionLabels: { TextLabel } = {}
for index, rarity in Mining.rarities() do
	local gem = Mining.gem(rarity)
	collectionLabels[index] = make_label(
		panel,
		"???",
		UDim2.fromOffset(22 + (index - 1) * 68, 166),
		UDim2.fromOffset(64, 16),
		MUTED,
		12,
		Enum.Font.GothamMedium
	)
	collectionLabels[index].Text = "???"
	collectionLabels[index].TextColor3 = MUTED
	collectionLabels[index].Name = gem.id
end

local function viewport_width(): number
	local camera = workspace.CurrentCamera
	return if camera then camera.ViewportSize.X else 1280
end

local hint = Instance.new("Frame")
hint.Name = "Hint"
hint.AnchorPoint = Vector2.new(0.5, 1)
hint.Position = UDim2.new(0.5, 0, 1, -24)
hint.Size = UDim2.fromOffset(math.clamp(viewport_width() - 32, 300, 470), 40)
hint.BackgroundColor3 = PANEL
hint.BackgroundTransparency = 0.15
hint.BorderSizePixel = 0
hint.Parent = gui

local hintCorner = Instance.new("UICorner")
hintCorner.CornerRadius = UDim.new(0, 10)
hintCorner.Parent = hint

local hintLabel = make_label(
	hint,
	"Click with your pickaxe or hold E · Upgrade at the pad",
	UDim2.fromOffset(0, 10),
	UDim2.fromScale(1, 20),
	WHITE,
	13,
	Enum.Font.Gotham
)
hintLabel.TextXAlignment = Enum.TextXAlignment.Center

local function fit_hint()
	hint.Size = UDim2.fromOffset(math.clamp(viewport_width() - 32, 300, 470), 40)
end
fit_hint()
if workspace.CurrentCamera then
	workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(fit_hint)
end

local activeToast: Frame? = nil
local toastSerial = 0

local function show_toast(message: string, accentColor: Color3?)
	toastSerial += 1
	local serial = toastSerial
	if activeToast and activeToast.Parent then
		activeToast:Destroy()
	end

	local card = accentColor ~= nil
	local color = accentColor or GOLD
	local height = if card then 96 else 52

	local toast = Instance.new("Frame")
	toast.AnchorPoint = Vector2.new(0.5, 0)
	toast.Position = UDim2.new(0.5, 0, 0, 74)
	toast.Size = UDim2.fromOffset(math.clamp(viewport_width() - 32, 300, 560), height)
	toast.BackgroundColor3 = PANEL
	toast.BackgroundTransparency = 0.06
	toast.BorderSizePixel = 0
	toast.Parent = gui
	activeToast = toast

	local toastCorner = Instance.new("UICorner")
	toastCorner.CornerRadius = UDim.new(0, 12)
	toastCorner.Parent = toast

	local toastStroke = Instance.new("UIStroke")
	toastStroke.Color = color
	toastStroke.Transparency = 0.25
	toastStroke.Thickness = if card then 2 else 1
	toastStroke.Parent = toast

	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Position = UDim2.fromOffset(16, 0)
	label.Size = UDim2.new(1, -32, 1, 0)
	label.Font = Enum.Font.GothamBold
	label.Text = message
	label.TextColor3 = color
	label.TextSize = if card then 14 else 16
	label.TextWrapped = true
	label.TextXAlignment = Enum.TextXAlignment.Center
	label.Parent = toast

	TweenService:Create(
		toast,
		TweenInfo.new(0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
		{ Position = UDim2.new(0.5, 0, 0, 96) }
	):Play()

	task.delay(if card then 3.9 else 2.6, function()
		if serial ~= toastSerial then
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
			if activeToast == toast then
				activeToast = nil
			end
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
	local equipped = string_attribute("Equipped", "None")
	gemsValue.Text = tostring(number_attribute("Gems", 0))
	powerValue.Text = string.format("%.2fx", number_attribute("Power", 1))
	pickaxeLabel.Text = "PICKAXE Lv " .. tostring(number_attribute("Pickaxe", 1))
	collectionLabel.Text = string.format("COLLECTION %d/4", number_attribute("Collection", 0))
	equippedLabel.Text = "Equipped: " .. equipped

	local found: { [string]: boolean } = {}
	for id in string.gmatch(string_attribute("CollectionIds", ""), "[^,]+") do
		found[id] = true
	end
	for index, rarity in Mining.rarities() do
		local gem = Mining.gem(rarity)
		local label = collectionLabels[index]
		if found[gem.id] then
			label.Text = gem.name
			label.TextColor3 = if equipped == gem.name
				then GOLD
				else Color3.fromRGB(gem.color[1], gem.color[2], gem.color[3])
		else
			label.Text = "???"
			label.TextColor3 = MUTED
		end
	end
end

for _, name in { "Gems", "Power", "Pickaxe", "Collection", "CollectionIds", "Equipped" } do
	player:GetAttributeChangedSignal(name):Connect(refresh)
end

player:GetAttributeChangedSignal("LastFindEvent"):Connect(function()
	local event = player:GetAttribute("LastFindEvent")
	if typeof(event) ~= "string" then
		return
	end
	local _, gemId, firstFlag, message = string.match(event, "^(%d+)|([^|]*)|([01])|(.*)$")
	if not message then
		return
	end
	local gem = if gemId ~= "" then Mining.by_id(gemId) else nil
	if firstFlag == "1" and gem then
		local color = Color3.fromRGB(gem.color[1], gem.color[2], gem.color[3])
		local text = string.format(
			"NEW GEM — %s\n%s · %.2fx · %s",
			gem.name,
			gem.rarity,
			gem.power,
			gem.blurb
		)
		show_toast(text, color)
	else
		show_toast(message)
	end
end)

refresh()

task.delay(1, function()
	if number_attribute("Collection", 0) == 0 then
		show_toast("Hold E at a glowing vein to find your first gem")
	end
end)
