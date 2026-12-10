--!strict
-- The three-card party has a visible consequence: one coloured trail ribbon per equipped
-- card, attached to the local character. This is cosmetic and local; the server owns the
-- stats and never reads a trail.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Cards = require(Shared:WaitForChild("Cards"))

local player = Players.LocalPlayer
local PartyTrail = {}

local folder: Folder? = nil
local characterConnection: RBXScriptConnection? = nil
local runConnection: RBXScriptConnection? = nil
local rainbowTrail: Trail? = nil
local attributeConnections: { RBXScriptConnection } = {}

local function color_for(id: string): Color3?
	local template = Cards.by_id(id)
	if not template then
		return nil
	end
	return Color3.fromRGB(template.color[1], template.color[2], template.color[3])
end

local function make_trail(root: BasePart, index: number, id: string): ()
	local color = color_for(id)
	if not color then
		return
	end
	local a0 = Instance.new("Attachment")
	a0.Name = string.format("PartyTrailA%d", index)
	a0.Position = Vector3.new(-1.5 + index * 0.7, 0.6, 0)
	a0.Parent = root
	local a1 = Instance.new("Attachment")
	a1.Name = string.format("PartyTrailB%d", index)
	a1.Position = Vector3.new(-1.5 + index * 0.7, -1.1, 0)
	a1.Parent = root
	local trail = Instance.new("Trail")
	trail.Name = string.format("PartyTrail_%s", id)
	trail.Attachment0 = a0
	trail.Attachment1 = a1
	trail.Color = ColorSequence.new(color, color:Lerp(Color3.new(1, 1, 1), 0.35))
	trail.LightEmission = 0.35
	trail.Lifetime = 0.4
	trail.MinLength = 0.1
	trail.FaceCamera = true
	trail.WidthScale = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 1),
		NumberSequenceKeypoint.new(1, 0),
	})
	trail.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0.25),
		NumberSequenceKeypoint.new(1, 1),
	})
	trail.Parent = folder or root
end

-- Every player keeps a rainbow ribbon while they run, even with no cards equipped.
-- The deck ribbons are optional; this one is the trail the player expects to see.
local function make_rainbow(root: BasePart): Trail
	local top = Instance.new("Attachment")
	top.Name = "RainbowTrailTop"
	top.Position = Vector3.new(0, 0.35, 0.55)
	top.Parent = root
	local bottom = Instance.new("Attachment")
	bottom.Name = "RainbowTrailBottom"
	bottom.Position = Vector3.new(0, -1.25, 0.55)
	bottom.Parent = root
	local trail = Instance.new("Trail")
	trail.Name = "RainbowRunTrail"
	trail.Attachment0 = top
	trail.Attachment1 = bottom
	trail.Color = ColorSequence.new({
		ColorSequenceKeypoint.new(0.0, Color3.fromRGB(255, 74, 74)),
		ColorSequenceKeypoint.new(0.16, Color3.fromRGB(255, 158, 66)),
		ColorSequenceKeypoint.new(0.33, Color3.fromRGB(255, 235, 92)),
		ColorSequenceKeypoint.new(0.5, Color3.fromRGB(92, 232, 120)),
		ColorSequenceKeypoint.new(0.66, Color3.fromRGB(88, 214, 255)),
		ColorSequenceKeypoint.new(0.83, Color3.fromRGB(112, 128, 255)),
		ColorSequenceKeypoint.new(1.0, Color3.fromRGB(198, 112, 255)),
	})
	trail.LightEmission = 0.65
	trail.Lifetime = 0.5
	trail.MinLength = 0.1
	trail.FaceCamera = true
	trail.WidthScale = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 1),
		NumberSequenceKeypoint.new(1, 0),
	})
	trail.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0.18),
		NumberSequenceKeypoint.new(1, 1),
	})
	trail.Enabled = false
	trail.Parent = folder or root
	return trail
end

local function bind_running(character: Model): ()
	if runConnection then
		runConnection:Disconnect()
		runConnection = nil
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local trail = rainbowTrail
	if not humanoid or not trail then
		return
	end
	local function update(speed: number)
		trail.Enabled = speed > 0.5
	end
	runConnection = humanoid.Running:Connect(update)
	update(if humanoid.MoveDirection.Magnitude > 0.1 then humanoid.WalkSpeed else 0)
end

local function rebuild(): ()
	if folder then
		folder:Destroy()
	end
	folder = nil
	if runConnection then
		runConnection:Disconnect()
		runConnection = nil
	end
	rainbowTrail = nil
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return
	end
	-- Attachments must live on a BasePart, so clean the previous names off the root
	-- before building the next party's ribbons.
	for _, child in root:GetChildren() do
		if string.match(child.Name, "^PartyTrail[AB]%d+$") then
			child:Destroy()
		end
	end
	local container = Instance.new("Folder")
	container.Name = "HiddenGemsPartyTrails"
	container.Parent = character
	folder = container
	rainbowTrail = make_rainbow(root)
	bind_running(character)

	local deck = tostring(player:GetAttribute("DeckData") or "")
	local ids: { string } = {}
	for id in string.gmatch(deck, "[^,]+") do
		if Cards.by_id(id) then
			table.insert(ids, id)
		end
	end
	for index, id in ids do
		make_trail(root, index, id)
	end
end

local function on_character(_character: Model): ()
	if folder then
		folder:Destroy()
		folder = nil
	end
	rebuild()
end

function PartyTrail.start()
	if characterConnection then
		return
	end
	characterConnection = player.CharacterAdded:Connect(on_character)
	for _, name in { "DeckData", "CardData" } do
		table.insert(attributeConnections, player:GetAttributeChangedSignal(name):Connect(rebuild))
	end
	rebuild()
end

function PartyTrail.stop()
	if characterConnection then
		characterConnection:Disconnect()
		characterConnection = nil
	end
	if runConnection then
		runConnection:Disconnect()
		runConnection = nil
	end
	rainbowTrail = nil
	for _, connection in attributeConnections do
		connection:Disconnect()
	end
	attributeConnections = {}
	if folder then
		folder:Destroy()
		folder = nil
	end
end

return PartyTrail
