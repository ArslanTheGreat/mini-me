--!nonstrict
-- StarterPlayerScripts/BetaClient/GirlCompanions
-- Pass 60: her art card floats out to the right and trails behind with a slight lag, so it reads as a
-- companion showing her off. B switches the floating cards. Nothing here binds the right mouse button.
--
-- PASS 200: THE SHOULDER COMPANION IS GONE, BY THE OWNER'S WORD. This module drew a small character that rode
-- the right shoulder, its own parts, its own behaviour states and its own lantern light. All of that is removed,
-- and nothing else changes: the cards still float, trail, breathe and turn as they did.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local CardArt = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CardArt"))
local function findWait(parent: Instance, name: string, tries: number?)
	local limit = tries or 60
	local found = parent:FindFirstChild(name)
	local n = 0
	while not found and n < limit do
		task.wait(0.5)
		found = parent:FindFirstChild(name)
		n += 1
	end
	return found
end
local remotes = findWait(ReplicatedStorage, "GirlCardRemotes")
if not remotes then
	print("[Companions] no GirlCardRemotes after 30 s: floating cards stay off, the rest of the HUD is unaffected")
	return
end
local StateFn = findWait(remotes, "State", 20)
local changedEvent = findWait(remotes, "Changed", 20)
local revealEvent = findWait(remotes, "Reveal", 20)
if not StateFn or not changedEvent then
	print("[Companions] GirlCardRemotes is incomplete: floating cards stay off")
	return
end

local state = { girls = {}, party = { "mica" } }
local cardsOn = true
-- pass 39: the redesigned face is wider and taller; the floating billboard grows to 4.0 studs wide
-- and keeps the card's own shape
local CARD_W_SCALE = 4.0
local CARD_H_SCALE = CARD_W_SCALE * CardArt.H / CardArt.W
local MAX_CARDS = 3
-- pass 50: keep the floating cards off walls, the ground, cliff edges and the player's head
local CARD_HALF_H = CARD_H_SCALE * 0.5
local WORLD_MARGIN = 0.35
local HEAD_CLEARANCE = 13 / 5
local CLEAR_STEPS = 4
-- pass 70: travel snap, ride clearance, NPC prompt clearance
local ZONE_SNAP_DISTANCE = 48
local FOLLOW_RATE = 9
local RIDE_FOLLOW_RATE = 18
local RIDE_CLEARANCE = 4.2
local NPC_CLEARANCE = 4.5
local NPC_NEAR = 14
local NPC_CACHE_SECONDS = 1.0
-- pass 71: party spacing, stair floor clamp, idle settle and find plinth anchors
local PARTY_SPACING = 4.2
local PARTY_SPACING_PASSES = 2
local STAIR_PROBE_STEP = 1.5
local STAIR_FLOAT_MARGIN = 2.4
local IDLE_SETTLE_SECONDS = 1.2
local STILL_EPSILON = 0.08
local FIND_PLINTH_PREFIX = "Find "
local FIND_CREST_PREFIX = "Crest "
-- pass 72: Great Tree route guard, travel arrival and card page overlay
local ROUTE_DROP_LIMIT = 4.5
local ROUTE_PULLBACK_STEPS = 6
local ROUTE_PULLBACK_STEP = 13 / 20
local ROUTE_SIDE_STEP = 2.4
local ROUTE_FLOOR_PROBE = 24
-- pass 40: no lead shrink; the full redesigned card clears the town board and the Lost Meridian
-- portal by its lead offset instead of a smaller billboard

local folder = Instance.new("Folder")
folder.Name = "GirlCompanions"
folder.Parent = workspace

-- floating cards live on their own parts, so they can trail and turn
local cards = {} -- { part, gui, girlId, slot, sig }
local smoothed = {} -- trail CFrame per card slot, cleared when cards rebuild
local lastParty = ""
local spawnToken = 0
local lastRootPos = nil
local lastRiding = false
local lastMovePos = nil
local stillFor = 0
local lastOverlay = false
local npcPromptCache = {}
local npcPromptAt = -math.huge

local function partyList()
	return type(state.party) == "table" and state.party or {}
end

local function partyKey()
	local parts = {}
	local seen = {}
	for _, id in ipairs(partyList()) do
		if type(id) == "string" and not seen[id] and #parts < MAX_CARDS then
			seen[id] = true
			table.insert(parts, id)
		end
	end
	return parts
end


local function tableOf(value)
	return type(value) == "table" and value or {}
end

local function sanitizeState()
	local rawGirls = tableOf(state.girls)
	local rawParty = tableOf(state.party)
	state.girls = tableOf(state.girls)
	state.party = tableOf(state.party)
	local girls = {}
	for _, g in ipairs(rawGirls) do
		if type(g) == "table" and type(g.id) == "string" then
			table.insert(girls, g)
		end
	end
	state.girls = girls
	-- Pass 60: a party swap that removed a girl drops her id so no wrong companion can be built.
	local known = {}
	for _, g in ipairs(girls) do
		known[g.id] = true
	end
	local party = {}
	for _, id in ipairs(rawParty) do
		if type(id) == "string" and id ~= "" then
			if known[id] then
				table.insert(party, id)
			end
		end
	end
	state.party = party
end

local function girlById(id)
	local list = type(state.girls) == "table" and state.girls or {}
	for _, g in ipairs(list) do
		if type(g) == "table" and g.id == id then
			return g
		end
	end
	return nil
end

local function root()
	local ch = player.Character
	local r = ch and ch:FindFirstChild("HumanoidRootPart")
	if not r or not r:IsA("BasePart") then
		return nil
	end
	return r
end

-- ---------------------------------------------------------------- the floating cards
local function makeCard(slot, girl)
	local part = Instance.new("Part")
	part.Name = "Card anchor " .. slot
	part.Size = Vector3.new(0.2, 0.2, 0.2)
	part.Transparency = 1
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.Parent = folder

	local gui = Instance.new("BillboardGui")
	gui.Name = "Card " .. slot
	gui.Size = UDim2.fromScale(CARD_W_SCALE, CARD_H_SCALE)
	gui.AlwaysOnTop = false
	gui.LightInfluence = 0
	gui.MaxDistance = 120
	gui.Adornee = part
	gui.Parent = part
	gui.Enabled = false
	local backShadow = Instance.new("Frame")
	backShadow.Name = "Back shadow"
	backShadow.AnchorPoint = Vector2.new(0.5, 0.5)
	backShadow.Position = UDim2.fromScale(0.5, 0.5)
	backShadow.Size = UDim2.fromScale(1.14, 1.12)
	backShadow.BackgroundColor3 = Color3.fromRGB(8, 7, 9)
	backShadow.BackgroundTransparency = 0.72
	backShadow.BorderSizePixel = 0
	backShadow.ZIndex = 0
	backShadow.Parent = gui
	local backShadowCorner = Instance.new("UICorner")
	backShadowCorner.CornerRadius = UDim.new(0.1, 0)
	backShadowCorner.Parent = backShadow
	local backShadowEdge = Instance.new("UIStroke")
	backShadowEdge.Name = "Back shadow edge"
	backShadowEdge.Color = Color3.fromRGB(110, 103, 92)
	backShadowEdge.Thickness = 1
	backShadowEdge.Transparency = 0.85
	backShadowEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	backShadowEdge.Parent = backShadow
	local backShadowBase = Instance.new("Frame")
	backShadowBase.Name = "Back shadow base"
	backShadowBase.AnchorPoint = Vector2.new(0.5, 0.5)
	backShadowBase.Position = UDim2.fromScale(0.5, 0.92)
	backShadowBase.Size = UDim2.fromScale(0.82, 0.02)
	backShadowBase.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backShadowBase.BackgroundTransparency = 0.82
	backShadowBase.BorderSizePixel = 0
	backShadowBase.ZIndex = 0
	backShadowBase.Parent = backShadow
	local backShadowTop = Instance.new("Frame")
	backShadowTop.Name = "Back shadow top"
	backShadowTop.AnchorPoint = Vector2.new(0.5, 0.5)
	backShadowTop.Position = UDim2.fromScale(0.5, 0.08)
	backShadowTop.Size = UDim2.fromScale(0.82, 0.02)
	backShadowTop.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backShadowTop.BackgroundTransparency = 0.85
	backShadowTop.BorderSizePixel = 0
	backShadowTop.ZIndex = 0
	backShadowTop.Parent = backShadow
	local backShadowLeft = Instance.new("Frame")
	backShadowLeft.Name = "Back shadow side rail left"
	backShadowLeft.AnchorPoint = Vector2.new(0.5, 0.5)
	backShadowLeft.Position = UDim2.fromScale(0.08, 0.5)
	backShadowLeft.Size = UDim2.fromScale(0.015, 0.82)
	backShadowLeft.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backShadowLeft.BackgroundTransparency = 0.85
	backShadowLeft.BorderSizePixel = 0
	backShadowLeft.ZIndex = 0
	backShadowLeft.Parent = backShadow
	local backShadowRight = Instance.new("Frame")
	backShadowRight.Name = "Back shadow side rail right"
	backShadowRight.AnchorPoint = Vector2.new(0.5, 0.5)
	backShadowRight.Position = UDim2.fromScale(0.92, 0.5)
	backShadowRight.Size = UDim2.fromScale(0.015, 0.82)
	backShadowRight.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backShadowRight.BackgroundTransparency = 0.85
	backShadowRight.BorderSizePixel = 0
	backShadowRight.ZIndex = 0
	backShadowRight.Parent = backShadow
	local backShadowCornerTopLeft = Instance.new("Frame")
	backShadowCornerTopLeft.Name = "Back shadow corner top left"
	backShadowCornerTopLeft.AnchorPoint = Vector2.new(0.5, 0.5)
	backShadowCornerTopLeft.Position = UDim2.fromScale(0.08, 0.08)
	backShadowCornerTopLeft.Size = UDim2.fromScale(0.03, 0.03)
	backShadowCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backShadowCornerTopLeft.BackgroundTransparency = 0.85
	backShadowCornerTopLeft.BorderSizePixel = 0
	backShadowCornerTopLeft.ZIndex = 0
	backShadowCornerTopLeft.Parent = backShadow
	local backShadowCornerTopRight = Instance.new("Frame")
	backShadowCornerTopRight.Name = "Back shadow corner top right"
	backShadowCornerTopRight.AnchorPoint = Vector2.new(0.5, 0.5)
	backShadowCornerTopRight.Position = UDim2.fromScale(0.89, 0.08)
	backShadowCornerTopRight.Size = UDim2.fromScale(0.03, 0.03)
	backShadowCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backShadowCornerTopRight.BackgroundTransparency = 0.85
	backShadowCornerTopRight.BorderSizePixel = 0
	backShadowCornerTopRight.ZIndex = 0
	backShadowCornerTopRight.Parent = backShadow
	local backShadowCornerBottomLeft = Instance.new("Frame")
	backShadowCornerBottomLeft.Name = "Back shadow corner bottom left"
	backShadowCornerBottomLeft.AnchorPoint = Vector2.new(0.5, 0.5)
	backShadowCornerBottomLeft.Position = UDim2.fromScale(0.08, 0.91)
	backShadowCornerBottomLeft.Size = UDim2.fromScale(0.03, 0.03)
	backShadowCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backShadowCornerBottomLeft.BackgroundTransparency = 0.85
	backShadowCornerBottomLeft.BorderSizePixel = 0
	backShadowCornerBottomLeft.ZIndex = 0
	backShadowCornerBottomLeft.Parent = backShadow
	local backShadowCornerBottomRight = Instance.new("Frame")
	backShadowCornerBottomRight.Name = "Back shadow corner bottom right"
	backShadowCornerBottomRight.AnchorPoint = Vector2.new(0.5, 0.5)
	backShadowCornerBottomRight.Position = UDim2.fromScale(0.89, 0.91)
	backShadowCornerBottomRight.Size = UDim2.fromScale(0.03, 0.03)
	backShadowCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backShadowCornerBottomRight.BackgroundTransparency = 0.85
	backShadowCornerBottomRight.BorderSizePixel = 0
	backShadowCornerBottomRight.ZIndex = 0
	backShadowCornerBottomRight.Parent = backShadow
	local backDrop = Instance.new("Frame")
	backDrop.Name = "Back drop"
	backDrop.AnchorPoint = Vector2.new(0.5, 0.5)
	backDrop.Position = UDim2.fromScale(0.5, 0.5)
	backDrop.Size = UDim2.fromScale(1.08, 1.08)
	backDrop.BackgroundColor3 = Color3.fromRGB(12, 10, 14)
	backDrop.BackgroundTransparency = 0.55
	backDrop.BorderSizePixel = 0
	backDrop.ZIndex = 0
	backDrop.Parent = gui
	local backDropCorner = Instance.new("UICorner")
	backDropCorner.CornerRadius = UDim.new(0.09, 0)
	backDropCorner.Parent = backDrop
	local backDropEdge = Instance.new("UIStroke")
	backDropEdge.Name = "Back drop edge"
	backDropEdge.Color = Color3.fromRGB(110, 103, 92)
	backDropEdge.Thickness = 1
	backDropEdge.Transparency = 0.7
	backDropEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	backDropEdge.Parent = backDrop
	local backDropBase = Instance.new("Frame")
	backDropBase.Name = "Back drop base"
	backDropBase.AnchorPoint = Vector2.new(0.5, 0.5)
	backDropBase.Position = UDim2.fromScale(0.5, 0.94)
	backDropBase.Size = UDim2.fromScale(0.82, 0.02)
	backDropBase.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backDropBase.BackgroundTransparency = 0.85
	backDropBase.BorderSizePixel = 0
	backDropBase.ZIndex = 0
	backDropBase.Parent = backDrop
	local backDropTop = Instance.new("Frame")
	backDropTop.Name = "Back drop top"
	backDropTop.AnchorPoint = Vector2.new(0.5, 0.5)
	backDropTop.Position = UDim2.fromScale(0.5, 0.06)
	backDropTop.Size = UDim2.fromScale(0.82, 0.02)
	backDropTop.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backDropTop.BackgroundTransparency = 0.8
	backDropTop.BorderSizePixel = 0
	backDropTop.ZIndex = 0
	backDropTop.Parent = backDrop
	for _, cap in ipairs({
		{ 0.06, 0.06, 0.08, 0.018 }, { 0.06, 0.06, 0.012, 0.06 },
		{ 0.86, 0.06, 0.08, 0.018 }, { 0.928, 0.06, 0.012, 0.06 },
		{ 0.06, 0.922, 0.08, 0.018 }, { 0.06, 0.88, 0.012, 0.06 },
		{ 0.86, 0.922, 0.08, 0.018 }, { 0.928, 0.88, 0.012, 0.06 },
	}) do
		local dropCorner = Instance.new("Frame")
		dropCorner.Name = "Back drop corner"
		dropCorner.Position = UDim2.fromScale(cap[1], cap[2])
		dropCorner.Size = UDim2.fromScale(cap[3], cap[4])
		dropCorner.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
		dropCorner.BackgroundTransparency = 0.75
		dropCorner.BorderSizePixel = 0
		dropCorner.ZIndex = 0
		dropCorner.Parent = backDrop
	end
	local backDropSideLeft = Instance.new("Frame")
	backDropSideLeft.Name = "Back drop side rail left"
	backDropSideLeft.AnchorPoint = Vector2.new(0.5, 0.5)
	backDropSideLeft.Position = UDim2.fromScale(0.066, 0.5)
	backDropSideLeft.Size = UDim2.fromScale(0.012, 0.78)
	backDropSideLeft.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backDropSideLeft.BackgroundTransparency = 0.85
	backDropSideLeft.BorderSizePixel = 0
	backDropSideLeft.ZIndex = 0
	backDropSideLeft.Parent = backDrop
	local backDropSideRight = Instance.new("Frame")
	backDropSideRight.Name = "Back drop side rail right"
	backDropSideRight.AnchorPoint = Vector2.new(0.5, 0.5)
	backDropSideRight.Position = UDim2.fromScale(0.934, 0.5)
	backDropSideRight.Size = UDim2.fromScale(0.012, 0.78)
	backDropSideRight.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backDropSideRight.BackgroundTransparency = 0.85
	backDropSideRight.BorderSizePixel = 0
	backDropSideRight.ZIndex = 0
	backDropSideRight.Parent = backDrop
	local back = Instance.new("Frame")
	back.Name = "Card back"
	back.AnchorPoint = Vector2.new(0.5, 0.5)
	back.Position = UDim2.fromScale(0.5, 0.5)
	back.Size = UDim2.fromScale(1.04, 1.03)
	back.BackgroundColor3 = Color3.fromRGB(18, 16, 14)
	back.BackgroundTransparency = 0.35
	back.BorderSizePixel = 0
	back.ZIndex = 0
	back.Parent = gui
	local backCorner = Instance.new("UICorner")
	backCorner.CornerRadius = UDim.new(0.08, 0)
	backCorner.Parent = back
	local backEdge = Instance.new("UIStroke")
	backEdge.Name = "Back edge"
	backEdge.Color = Color3.fromRGB(110, 103, 92)
	backEdge.Thickness = 1
	backEdge.Transparency = 0.6
	backEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	backEdge.Parent = back
	local backRim = Instance.new("Frame")
	backRim.Name = "Back rim line"
	backRim.AnchorPoint = Vector2.new(0.5, 0.5)
	backRim.Position = UDim2.fromScale(0.5, 0.5)
	backRim.Size = UDim2.fromScale(0.985, 0.99)
	backRim.BackgroundTransparency = 1
	backRim.BorderSizePixel = 0
	backRim.ZIndex = 0
	backRim.Parent = back
	local backRimCorner = Instance.new("UICorner")
	backRimCorner.CornerRadius = UDim.new(0.07, 0)
	backRimCorner.Parent = backRim
	local backRimEdge = Instance.new("UIStroke")
	backRimEdge.Name = "Back rim edge"
	backRimEdge.Color = Color3.fromRGB(110, 103, 92)
	backRimEdge.Thickness = 1
	backRimEdge.Transparency = 0.55
	backRimEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	backRimEdge.Parent = backRim
	local backSpine = Instance.new("Frame")
	backSpine.Name = "Back spine line"
	backSpine.AnchorPoint = Vector2.new(0.5, 0.5)
	backSpine.Position = UDim2.fromScale(0.14, 0.5)
	backSpine.Size = UDim2.fromScale(0.012, 0.76)
	backSpine.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backSpine.BackgroundTransparency = 0.82
	backSpine.BorderSizePixel = 0
	backSpine.ZIndex = 0
	backSpine.Parent = back
	local backSpineTop = Instance.new("Frame")
	backSpineTop.Name = "Back spine top"
	backSpineTop.AnchorPoint = Vector2.new(0.5, 0.5)
	backSpineTop.Position = UDim2.fromScale(0.5, 0.04)
	backSpineTop.Size = UDim2.fromScale(1, 0.03)
	backSpineTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backSpineTop.BackgroundTransparency = 0.55
	backSpineTop.BorderSizePixel = 0
	backSpineTop.ZIndex = 1
	backSpineTop.Parent = backSpine
	local backSpineFoot = Instance.new("Frame")
	backSpineFoot.Name = "Back spine foot"
	backSpineFoot.AnchorPoint = Vector2.new(0.5, 0.5)
	backSpineFoot.Position = UDim2.fromScale(0.5, 0.96)
	backSpineFoot.Size = UDim2.fromScale(1, 0.03)
	backSpineFoot.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backSpineFoot.BackgroundTransparency = 0.6
	backSpineFoot.BorderSizePixel = 0
	backSpineFoot.ZIndex = 1
	backSpineFoot.Parent = backSpine
	local backSpineTopNeck = Instance.new("Frame")
	backSpineTopNeck.Name = "Back spine upper neck"
	backSpineTopNeck.AnchorPoint = Vector2.new(0.5, 0.5)
	backSpineTopNeck.Position = UDim2.fromScale(0.5, 0.09)
	backSpineTopNeck.Size = UDim2.fromScale(1, 0.13)
	backSpineTopNeck.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backSpineTopNeck.BackgroundTransparency = 0.75
	backSpineTopNeck.BorderSizePixel = 0
	backSpineTopNeck.ZIndex = 0
	local backSpineFootNeck = Instance.new("Frame")
	backSpineFootNeck.Name = "Back spine lower neck"
	backSpineFootNeck.AnchorPoint = Vector2.new(0.5, 0.5)
	backSpineFootNeck.Position = UDim2.fromScale(0.5, 0.91)
	backSpineFootNeck.Size = UDim2.fromScale(1, 0.13)
	backSpineFootNeck.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backSpineFootNeck.BackgroundTransparency = 0.75
	backSpineFootNeck.BorderSizePixel = 0
	backSpineFootNeck.ZIndex = 0
	backSpineFootNeck.Parent = backSpine
	backSpineTopNeck.Parent = backSpine
	local backInset = Instance.new("Frame")
	backInset.Name = "Back inset"
	backInset.AnchorPoint = Vector2.new(0.5, 0.5)
	backInset.Position = UDim2.fromScale(0.5, 0.5)
	backInset.Size = UDim2.fromScale(0.9, 0.92)
	backInset.BackgroundTransparency = 1
	backInset.BorderSizePixel = 0
	backInset.ZIndex = 0
	backInset.Parent = back
	local backInsetCorner = Instance.new("UICorner")
	backInsetCorner.CornerRadius = UDim.new(0.07, 0)
	backInsetCorner.Parent = backInset
	local backInsetEdge = Instance.new("UIStroke")
	backInsetEdge.Name = "Back inset edge"
	backInsetEdge.Color = Color3.fromRGB(54, 47, 40)
	backInsetEdge.Thickness = 1
	backInsetEdge.Transparency = 0.5
	backInsetEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	backInsetEdge.Parent = backInset
	local backInsetTop = Instance.new("Frame")
	backInsetTop.Name = "Back inset top"
	backInsetTop.AnchorPoint = Vector2.new(0.5, 0.5)
	backInsetTop.Position = UDim2.fromScale(0.5, 0.05)
	backInsetTop.Size = UDim2.fromScale(0.82, 0.018)
	backInsetTop.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backInsetTop.BackgroundTransparency = 0.78
	backInsetTop.BorderSizePixel = 0
	backInsetTop.ZIndex = 0
	backInsetTop.Parent = backInset
	local backInsetFoot = Instance.new("Frame")
	backInsetFoot.Name = "Back inset foot"
	backInsetFoot.AnchorPoint = Vector2.new(0.5, 0.5)
	backInsetFoot.Position = UDim2.fromScale(0.5, 0.95)
	backInsetFoot.Size = UDim2.fromScale(0.82, 0.018)
	backInsetFoot.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backInsetFoot.BackgroundTransparency = 0.85
	backInsetFoot.BorderSizePixel = 0
	backInsetFoot.ZIndex = 0
	backInsetFoot.Parent = backInset
	local backInsetLeft = Instance.new("Frame")
	backInsetLeft.Name = "Back inset side left"
	backInsetLeft.AnchorPoint = Vector2.new(0.5, 0.5)
	backInsetLeft.Position = UDim2.fromScale(0.05, 0.5)
	backInsetLeft.Size = UDim2.fromScale(0.012, 0.78)
	backInsetLeft.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backInsetLeft.BackgroundTransparency = 0.8
	backInsetLeft.BorderSizePixel = 0
	backInsetLeft.ZIndex = 0
	backInsetLeft.Parent = backInset
	local backInsetRight = Instance.new("Frame")
	backInsetRight.Name = "Back inset side right"
	backInsetRight.AnchorPoint = Vector2.new(0.5, 0.5)
	backInsetRight.Position = UDim2.fromScale(0.95, 0.5)
	backInsetRight.Size = UDim2.fromScale(0.012, 0.78)
	backInsetRight.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
	backInsetRight.BackgroundTransparency = 0.8
	backInsetRight.BorderSizePixel = 0
	backInsetRight.ZIndex = 0
	backInsetRight.Parent = backInset
	local backMedallion = Instance.new("Frame")
	backMedallion.Name = "Back medallion"
	backMedallion.AnchorPoint = Vector2.new(0.5, 0.5)
	backMedallion.Position = UDim2.fromScale(0.5, 0.5)
	backMedallion.Size = UDim2.fromScale(0.32, 0.20)
	backMedallion.BackgroundColor3 = Color3.fromRGB(26, 22, 20)
	backMedallion.BackgroundTransparency = 0.25
	backMedallion.BorderSizePixel = 0
	backMedallion.ZIndex = 0
	backMedallion.Parent = back
	local backMedallionRing = Instance.new("UIStroke")
	backMedallionRing.Name = "Back medallion ring"
	backMedallionRing.Color = Color3.fromRGB(186, 176, 158)
	backMedallionRing.Thickness = 1.5
	backMedallionRing.Transparency = 0.4
	backMedallionRing.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	backMedallionRing.Parent = backMedallion
	local backMedallionBar = Instance.new("Frame")
	backMedallionBar.Name = "Back medallion bar"
	backMedallionBar.AnchorPoint = Vector2.new(0.5, 0.5)
	backMedallionBar.Position = UDim2.fromScale(0.5, 0.5)
	backMedallionBar.Size = UDim2.fromScale(0.55, 0.08)
	backMedallionBar.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backMedallionBar.BackgroundTransparency = 0.3
	backMedallionBar.BorderSizePixel = 0
	backMedallionBar.ZIndex = 0
	backMedallionBar.Parent = backMedallion
	local backMedallionBarCapLeft = Instance.new("Frame")
	backMedallionBarCapLeft.Name = "Back medallion end cap left"
	backMedallionBarCapLeft.AnchorPoint = Vector2.new(0.5, 0.5)
	backMedallionBarCapLeft.Position = UDim2.fromScale(0.225, 0.5)
	backMedallionBarCapLeft.Size = UDim2.fromScale(0.02, 0.14)
	backMedallionBarCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backMedallionBarCapLeft.BackgroundTransparency = 0.5
	backMedallionBarCapLeft.BorderSizePixel = 0
	backMedallionBarCapLeft.ZIndex = 1
	local backMedallionBarCapRight = Instance.new("Frame")
	backMedallionBarCapRight.Name = "Back medallion end cap right"
	backMedallionBarCapRight.AnchorPoint = Vector2.new(0.5, 0.5)
	backMedallionBarCapRight.Position = UDim2.fromScale(0.755, 0.5)
	backMedallionBarCapRight.Size = UDim2.fromScale(0.02, 0.14)
	backMedallionBarCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backMedallionBarCapRight.BackgroundTransparency = 0.5
	backMedallionBarCapRight.BorderSizePixel = 0
	backMedallionBarCapRight.ZIndex = 1
	backMedallionBarCapRight.Parent = backMedallion
	backMedallionBarCapLeft.Parent = backMedallion
	local backMedallionTop = Instance.new("Frame")
	backMedallionTop.Name = "Back medallion top"
	backMedallionTop.AnchorPoint = Vector2.new(0.5, 0.5)
	backMedallionTop.Position = UDim2.fromScale(0.5, 0.18)
	backMedallionTop.Size = UDim2.fromScale(0.3, 0.04)
	backMedallionTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backMedallionTop.BackgroundTransparency = 0.55
	backMedallionTop.BorderSizePixel = 0
	backMedallionTop.ZIndex = 1
	backMedallionTop.Parent = backMedallion
	local backMedallionFoot = Instance.new("Frame")
	backMedallionFoot.Name = "Back medallion foot"
	backMedallionFoot.AnchorPoint = Vector2.new(0.5, 0.5)
	backMedallionFoot.Position = UDim2.fromScale(0.5, 0.82)
	backMedallionFoot.Size = UDim2.fromScale(0.3, 0.04)
	backMedallionFoot.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
	backMedallionFoot.BackgroundTransparency = 0.35
	backMedallionFoot.BorderSizePixel = 0
	backMedallionFoot.ZIndex = 1
	backMedallionFoot.Parent = backMedallion
	local backMedallionSideLeft = Instance.new("Frame")
	backMedallionSideLeft.Name = "Back medallion side rail left"
	backMedallionSideLeft.AnchorPoint = Vector2.new(0.5, 0.5)
	backMedallionSideLeft.Position = UDim2.fromScale(0.35, 0.5)
	backMedallionSideLeft.Size = UDim2.fromScale(0.02, 0.64)
	backMedallionSideLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backMedallionSideLeft.BackgroundTransparency = 0.55
	backMedallionSideLeft.BorderSizePixel = 0
	backMedallionSideLeft.ZIndex = 1
	backMedallionSideLeft.Parent = backMedallion
	local backMedallionSideRight = Instance.new("Frame")
	backMedallionSideRight.Name = "Back medallion side rail right"
	backMedallionSideRight.AnchorPoint = Vector2.new(0.5, 0.5)
	backMedallionSideRight.Position = UDim2.fromScale(0.63, 0.5)
	backMedallionSideRight.Size = UDim2.fromScale(0.02, 0.64)
	backMedallionSideRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backMedallionSideRight.BackgroundTransparency = 0.55
	backMedallionSideRight.BorderSizePixel = 0
	backMedallionSideRight.ZIndex = 1
	backMedallionSideRight.Parent = backMedallion
	for _, bracket in ipairs({
		{ 0.06, 0.08, 0.10, 0.012 }, { 0.06, 0.08, 0.012, 0.06 },
		{ 0.84, 0.08, 0.10, 0.012 }, { 0.938, 0.08, 0.012, 0.06 },
		{ 0.06, 0.90, 0.10, 0.012 }, { 0.06, 0.86, 0.012, 0.06 },
		{ 0.84, 0.90, 0.10, 0.012 }, { 0.938, 0.86, 0.012, 0.06 },
	}) do
		local cornerMark = Instance.new("Frame")
		cornerMark.Name = "Back corner"
		cornerMark.Position = UDim2.fromScale(bracket[1], bracket[2])
		cornerMark.Size = UDim2.fromScale(bracket[3], bracket[4])
		cornerMark.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
		cornerMark.BackgroundTransparency = 0.7
		cornerMark.BorderSizePixel = 0
		cornerMark.ZIndex = 0
		cornerMark.Parent = backInset
	end
	for _, cap in ipairs({
		{ 0.03, 0.04, 0.08, 0.015 }, { 0.03, 0.04, 0.015, 0.06 },
		{ 0.89, 0.04, 0.08, 0.015 }, { 0.955, 0.04, 0.015, 0.06 },
		{ 0.03, 0.945, 0.08, 0.015 }, { 0.03, 0.90, 0.015, 0.06 },
		{ 0.89, 0.945, 0.08, 0.015 }, { 0.955, 0.90, 0.015, 0.06 },
	}) do
		local frameCorner = Instance.new("Frame")
		frameCorner.Name = "Back frame corner"
		frameCorner.Position = UDim2.fromScale(cap[1], cap[2])
		frameCorner.Size = UDim2.fromScale(cap[3], cap[4])
		frameCorner.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
		frameCorner.BackgroundTransparency = 0.6
		frameCorner.BorderSizePixel = 0
		frameCorner.ZIndex = 0
		frameCorner.Parent = back
	end
	local backFrameTopRail = Instance.new("Frame")
	backFrameTopRail.Name = "Back frame top rail"
	backFrameTopRail.AnchorPoint = Vector2.new(0.5, 0.5)
	backFrameTopRail.Position = UDim2.fromScale(0.5, 0.048)
	backFrameTopRail.Size = UDim2.fromScale(0.78, 0.015)
	backFrameTopRail.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backFrameTopRail.BackgroundTransparency = 0.6
	backFrameTopRail.BorderSizePixel = 0
	backFrameTopRail.ZIndex = 0
	local backFrameBaseRail = Instance.new("Frame")
	backFrameBaseRail.Name = "Back frame base rail"
	backFrameBaseRail.AnchorPoint = Vector2.new(0.5, 0.5)
	backFrameBaseRail.Position = UDim2.fromScale(0.5, 0.952)
	backFrameBaseRail.Size = UDim2.fromScale(0.78, 0.015)
	backFrameBaseRail.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	backFrameBaseRail.BackgroundTransparency = 0.6
	backFrameBaseRail.BorderSizePixel = 0
	backFrameBaseRail.ZIndex = 0
	backFrameBaseRail.Parent = back
	backFrameTopRail.Parent = back
	local holder = Instance.new("Frame")
	holder.Name = "Card holder"
	holder.Size = UDim2.fromScale(1, 1)
	holder.BackgroundTransparency = 1
	holder.Parent = gui
	-- pass 41: hide every old backing layer so only the card face shows around the floating card.
	backShadow.Visible = false
	backDrop.Visible = false
	back.Visible = false
	return { part = part, gui = gui, slot = slot, girlId = girl and girl.id or nil, sig = nil }
end

-- PASS 201: BEHIND THE SHOULDER, NOT IN FRONT OF THE FACE. `-Z` is the way the body looks, so three offsets at
-- `-4.4` and further out put the lead card straight over the face from any front view. They trail now: right, a
-- little high, and behind.
-- pass 30 Play walk-around fix kept: the lead Mica card sat at (3.2, 3.4, 4.4) and covered the FOLLOW THE
-- BEAMS board at spawn. It sits further right and lower now; pass 31 lowers the other two cards too; cards stay on.
-- pass 42: reject a NaN or infinite CFrame from the trail math so a bad frame never makes a card vanish.
local function finiteCFrame(value, fallback)
	if typeof(value) ~= "CFrame" then
		return fallback
	end
	local p = value.Position
	local finiteX = p.X == p.X and p.X ~= math.huge and p.X ~= -math.huge
	local finiteY = p.Y == p.Y and p.Y ~= math.huge and p.Y ~= -math.huge
	local finiteZ = p.Z == p.Z and p.Z ~= math.huge and p.Z ~= -math.huge
	if not finiteX or not finiteY or not finiteZ then
		return fallback
	end
	return value
end

-- pass 39: bring the wider floating cards closer to the camera, still right of the shoulder
-- pass 40: keep the full 4.0 card size; the lead card clears the FOLLOW THE BEAMS board and the
-- Lost Meridian portal by moving further right and lower while staying close on z
-- pass 41: taller portrait card pulled back to the shoulder; lead offset 4.8, -1.7, 5.8, cards stay spaced
local OFFSETS = {
	[1] = CFrame.new(4.8, -1.7, 5.8),
	[2] = CFrame.new(10.2, -1.0, 6.2),
	[3] = CFrame.new(15.2, -1.7, 5.6),
}

local PHONE_OFFSET_X = 13 / 5

local function offsetFor(index)
	local i = tonumber(index)
	if not i or i ~= i or i == math.huge or i == -math.huge then
		i = 1
	end
	i = math.max(1, math.min(MAX_CARDS, math.floor(i)))
	return OFFSETS[i] or OFFSETS[1]
end

local function viewportOffset(index, viewW)
	local w = tonumber(viewW) or 1280
	if w ~= w or w < 1 or w == math.huge then
		w = 1280
	end
	local i = math.max(1, math.min(MAX_CARDS, math.floor(tonumber(index) or 1)))
	if w < 430 and i == 1 then
		return CFrame.new(PHONE_OFFSET_X, -1.7, 5.8)
	end
	return offsetFor(i)
end

local function uprightCFrame(value)
	if typeof(value) ~= "CFrame" then
		return CFrame.new()
	end
	local p = value.Position
	return CFrame.new(p.X, p.Y, p.Z)
end

local function clearCompanionCFrame(rootPart, target)
	if typeof(rootPart) ~= "Instance" or typeof(target) ~= "CFrame" then
		return target
	end
	local rootCf = rootPart.CFrame
	local rootPos = rootCf.Position
	local candidate = target
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.IgnoreWater = true
	local filter = {}
	if player.Character then
		table.insert(filter, player.Character)
	end
	table.insert(filter, folder)
	params.FilterDescendantsInstances = filter
	-- walls and props: pull the card back before the first hit
	local origin = rootPos + Vector3.new(0, HEAD_CLEARANCE, 0)
	local delta = candidate.Position - origin
	if delta.Magnitude > 0.05 then
		local wallHit = workspace:Raycast(origin, delta, params)
		if wallHit then
			local span = delta.Magnitude
			local safe = math.max(0.8, (wallHit.Distance or span) - CARD_W_SCALE * 0.5 - WORLD_MARGIN)
			local ratio = math.clamp(safe / math.max(span, 0.001), 0.15, 1)
			candidate = CFrame.new(origin + delta * ratio)
		end
	end
	-- ground: floor under the player sets the lowest safe card centre
	local rootDown = workspace:Raycast(rootPos + Vector3.new(0, 1, 0), Vector3.new(0, -8, 0), params)
	local floorY = rootDown and rootDown.Position.Y or (rootPos.Y - 3)
	local minY = floorY + CARD_HALF_H + WORLD_MARGIN
	-- cliff edges: if no floor under the card, pull it back toward the player
	local flat = Vector3.new(candidate.Position.X - rootPos.X, 0, candidate.Position.Z - rootPos.Z)
	local under = nil
	for step = 0, CLEAR_STEPS do
		local probe = Vector3.new(rootPos.X + flat.X * (1 - step / CLEAR_STEPS), 0, rootPos.Z + flat.Z * (1 - step / CLEAR_STEPS))
		local posXZ = probe
		local downHit = workspace:Raycast(Vector3.new(posXZ.X, math.max(candidate.Position.Y, minY) + CARD_HALF_H + 2, posXZ.Z), Vector3.new(0, -(CARD_HALF_H + 10), 0), params)
		if downHit then
			under = { x = posXZ.X, z = posXZ.Z, y = downHit.Position.Y }
			break
		end
	end
	if under then
		candidate = CFrame.new(under.x, math.max(candidate.Position.Y, minY), under.z)
	else
		-- no floor anywhere near: keep the card just above the player's own ground
		candidate = CFrame.new(rootPos.X + rootCf.RightVector.X * HEAD_CLEARANCE, math.max(rootPos.Y, minY), rootPos.Z + rootCf.RightVector.Z * HEAD_CLEARANCE)
	end
	-- never sit inside the player's head on small screens
	local dx = candidate.Position.X - rootPos.X
	local dz = candidate.Position.Z - rootPos.Z
	if dx * dx + dz * dz < HEAD_CLEARANCE * HEAD_CLEARANCE then
		local right = rootCf.RightVector
		local len = math.sqrt(right.X * right.X + right.Z * right.Z)
		if len > 0.001 then
			candidate = CFrame.new(rootPos.X + (right.X / len) * HEAD_CLEARANCE, candidate.Position.Y, rootPos.Z + (right.Z / len) * HEAD_CLEARANCE)
		end
	end
	if candidate.Position.Y < minY then
		candidate = CFrame.new(candidate.Position.X, minY, candidate.Position.Z)
	end
	return finiteCFrame(candidate, target)
end

local function companionSlotCFrame(rootPart, index)
	if typeof(rootPart) ~= "Instance" then
		return nil
	end
	local cf = rootPart.CFrame
	if typeof(cf) ~= "CFrame" then
		return nil
	end
	local camera = workspace.CurrentCamera
	local viewW = camera and camera.ViewportSize and camera.ViewportSize.X or 1280
	local target = cf * viewportOffset(index, viewW)
	target = finiteCFrame(target, cf * offsetFor(index))
	return finiteCFrame(target, cf * offsetFor(1))
end

local function partySlotLimit(viewW): number
	local w = tonumber(viewW)
	if w == nil then
		local camera = workspace.CurrentCamera
		w = (camera and camera.ViewportSize and tonumber(camera.ViewportSize.X)) or 1280
	end
	if w ~= w or w < 1 or w == math.huge then
		w = 1280
	end
	if w == -math.huge then
		w = 1280
	end
	if w < 700 then
		return 1
	end
	if w < 1280 then
		return 2
	end
	return MAX_CARDS
end

local function cardViewportLimit(): number
	return partySlotLimit()
end

local function cardViewportSlots(viewW): number
	return partySlotLimit(viewW)
end

local function isRiding(rootPart)
	local function nonEmpty(value)
		if type(value) == "string" then
			return string.find(value, "%S") ~= nil
		end
		if type(value) == "number" then
			return value == value and value ~= 0 and math.abs(value) ~= math.huge
		end
		return value == true
	end
	local okP, pRide = pcall(function()
		return player:GetAttribute("HG_Ride")
	end)
	if okP and nonEmpty(pRide) then
		return true
	end
	local okPR, pRiding = pcall(function()
		return player:GetAttribute("HG_Riding")
	end)
	if okPR and pRiding == true then
		return true
	end
	local character = player.Character
	if character then
		local okC, cRide = pcall(function()
			return character:GetAttribute("HG_Ride")
		end)
		if okC and nonEmpty(cRide) then
			return true
		end
		local okCR, cRiding = pcall(function()
			return character:GetAttribute("HG_Riding")
		end)
		if okCR and cRiding == true then
			return true
		end
	end
	return false
end

local function rideAsideCFrame(rootPart, target, index, riding)
	if not riding then
		return target
	end
	if typeof(rootPart) ~= "Instance" or typeof(target) ~= "CFrame" then
		return target
	end
	local rootCf = rootPart.CFrame
	local rootPos = rootCf.Position
	local right = rootCf.RightVector
	local flatRight = Vector3.new(right.X, 0, right.Z)
	if flatRight.Magnitude < 0.001 then
		flatRight = Vector3.new(1, 0, 0)
	end
	local unit = flatRight.Unit
	local slot = math.max(1, math.min(MAX_CARDS, math.floor(tonumber(index) or 1)))
	local need = RIDE_CLEARANCE + (slot - 1) * 0.8
	local dx = target.Position.X - rootPos.X
	local dz = target.Position.Z - rootPos.Z
	local alongRight = dx * unit.X + dz * unit.Z
	if alongRight < need then
		local shift = need - alongRight
		local candidate = CFrame.new(target.Position + Vector3.new(unit.X, 0, unit.Z) * shift)
		return finiteCFrame(candidate, target)
	end
	return target
end

local function collectNpcPrompts(now)
	if now - npcPromptAt < NPC_CACHE_SECONDS then
		return npcPromptCache
	end
	npcPromptAt = now
	local out = {}
	pcall(function()
		for _, item in ipairs(workspace:GetDescendants()) do
			if item:IsA("ProximityPrompt") and (item.Name == "HG_TalkPrompt" or item.Name == "TalkPrompt") then
				local parent = item.Parent
				if parent and parent:IsA("BasePart") then
					table.insert(out, parent.Position)
				end
			elseif item:IsA("BasePart") then
				local name = item.Name
				if string.find(name, "^Find ") and not string.find(name, "^Find ground ") and not string.find(name, "^Find step") and not string.find(name, "^Find lip") then
					table.insert(out, item.Position)
				elseif string.find(name, "^Crest ") then
					table.insert(out, item.Position)
				end
			end
		end
	end)
	npcPromptCache = out
	return npcPromptCache
end

local function avoidNpcCFrame(rootPart, target, now)
	if typeof(rootPart) ~= "Instance" or typeof(target) ~= "CFrame" then
		return target
	end
	local rootPos = rootPart.CFrame.Position
	local prompts = collectNpcPrompts(now)
	local nearest = nil
	local best = NPC_NEAR * NPC_NEAR
	for _, promptPos in ipairs(prompts) do
		local dx = promptPos.X - rootPos.X
		local dy = promptPos.Y - rootPos.Y
		local dz = promptPos.Z - rootPos.Z
		local flat = dx * dx + dz * dz
		if flat <= best and math.abs(dy) <= 8 then
			best = flat
			nearest = promptPos
		end
	end
	if not nearest then
		return target
	end
	local cand = target.Position
	local fromNpc = Vector3.new(cand.X - nearest.X, 0, cand.Z - nearest.Z)
	local dist = fromNpc.Magnitude
	if dist < NPC_CLEARANCE then
		local dir = if dist > 0.01 then fromNpc / dist else rootPart.CFrame.RightVector
		local flatDir = Vector3.new(dir.X, 0, dir.Z)
		if flatDir.Magnitude < 0.001 then
			flatDir = Vector3.new(1, 0, 0)
		end
		flatDir = flatDir.Unit
		cand = Vector3.new(nearest.X + flatDir.X * NPC_CLEARANCE, cand.Y, nearest.Z + flatDir.Z * NPC_CLEARANCE)
	end
	local toNpc = Vector3.new(nearest.X - rootPos.X, 0, nearest.Z - rootPos.Z)
	if toNpc.Magnitude > 0.01 then
		local dir = toNpc.Unit
		local rel = Vector3.new(cand.X - rootPos.X, 0, cand.Z - rootPos.Z)
		local along = rel:Dot(dir)
		local side = (rel - dir * along).Magnitude
		if along > 0 and side < NPC_CLEARANCE then
			local right = rootPart.CFrame.RightVector
			local rightFlat = Vector3.new(right.X, 0, right.Z)
			if rightFlat.Magnitude < 0.001 then
				rightFlat = Vector3.new(1, 0, 0)
			end
			rightFlat = rightFlat.Unit
			cand = Vector3.new(rootPos.X + dir.X * along + rightFlat.X * NPC_CLEARANCE, cand.Y, rootPos.Z + dir.Z * along + rightFlat.Z * NPC_CLEARANCE)
		end
	end
	return finiteCFrame(CFrame.new(cand), target)
end

local function partySpacingCFrame(rootPart, target, index, placed)
	if typeof(rootPart) ~= "Instance" or typeof(target) ~= "CFrame" then
		return target
	end
	if type(placed) ~= "table" then
		return target
	end
	local rootCf = rootPart.CFrame
	local back = -rootCf.LookVector
	local flatBack = Vector3.new(back.X, 0, back.Z)
	if flatBack.Magnitude < 0.001 then
		flatBack = Vector3.new(0, 0, 1)
	end
	flatBack = flatBack.Unit
	local cand = target
	for _ = 1, PARTY_SPACING_PASSES do
		for _, other in ipairs(placed) do
			if typeof(other) == "CFrame" then
				local dx = cand.Position.X - other.Position.X
				local dz = cand.Position.Z - other.Position.Z
				local dist = math.sqrt(dx * dx + dz * dz)
				if dist < PARTY_SPACING then
					local need = PARTY_SPACING - dist
					local ux, uz = flatBack.X, flatBack.Z
					cand = CFrame.new(cand.Position + Vector3.new(ux, 0, uz) * need)
				end
			end
		end
	end
	return finiteCFrame(cand, target)
end

local function stairClearCFrame(rootPart, target)
	if typeof(rootPart) ~= "Instance" or typeof(target) ~= "CFrame" then
		return target
	end
	local cand = target
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.IgnoreWater = true
	local filter = {}
	if player.Character then
		table.insert(filter, player.Character)
	end
	table.insert(filter, folder)
	params.FilterDescendantsInstances = filter
	local floorY = nil
	for _, dz in ipairs({ 0, STAIR_PROBE_STEP, -STAIR_PROBE_STEP }) do
		local origin = Vector3.new(cand.Position.X, cand.Position.Y + CARD_HALF_H + 4, cand.Position.Z + dz)
		local hit = workspace:Raycast(origin, Vector3.new(0, -(CARD_HALF_H + 12), 0), params)
		if hit and (not floorY or hit.Position.Y > floorY) then
			floorY = hit.Position.Y
		end
	end
	if floorY then
		local minY = floorY + CARD_HALF_H + WORLD_MARGIN
		local maxY = minY + STAIR_FLOAT_MARGIN
		if cand.Position.Y < minY then
			cand = CFrame.new(cand.Position.X, minY, cand.Position.Z)
		elseif cand.Position.Y > maxY then
			cand = CFrame.new(cand.Position.X, maxY, cand.Position.Z)
		end
	end
	return finiteCFrame(cand, target)
end

local function routeFloorAt(pos, params)
	local origin = Vector3.new(pos.X, pos.Y + CARD_HALF_H + 4, pos.Z)
	local hit = workspace:Raycast(origin, Vector3.new(0, -(CARD_HALF_H + ROUTE_FLOOR_PROBE), 0), params)
	return hit and hit.Position.Y or nil
end

local function routeGuardCFrame(rootPart, target, fallback)
	if typeof(rootPart) ~= "Instance" or typeof(target) ~= "CFrame" then
		return target
	end
	local rootPos = rootPart.CFrame.Position
	local cand = target
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.IgnoreWater = true
	local filter = {}
	if player.Character then
		table.insert(filter, player.Character)
	end
	table.insert(filter, folder)
	params.FilterDescendantsInstances = filter
	local rootFloor = routeFloorAt(rootPos, params)
	if not rootFloor then
		rootFloor = rootPos.Y - 3
	end
	local origin = rootPos + Vector3.new(0, HEAD_CLEARANCE, 0)
	local delta = cand.Position - origin
	local hit = workspace:Raycast(origin, delta, params)
	if hit then
		local right = rootPart.CFrame.RightVector
		local flatRight = Vector3.new(right.X, 0, right.Z)
		if flatRight.Magnitude < 0.001 then
			flatRight = Vector3.new(1, 0, 0)
		end
		flatRight = flatRight.Unit
		local step = ROUTE_SIDE_STEP
		for _, sign in ipairs({ 1, -1 }) do
			local trial = CFrame.new(cand.Position + flatRight * (step * sign))
			local trialDelta = trial.Position - origin
			if not workspace:Raycast(origin, trialDelta, params) then
				local floorY = routeFloorAt(trial.Position, params)
				if floorY and floorY >= rootFloor - ROUTE_DROP_LIMIT then
					cand = trial
					break
				end
			end
		end
	end
	for _ = 1, ROUTE_PULLBACK_STEPS do
		local floorY = routeFloorAt(cand.Position, params)
		if floorY and floorY >= rootFloor - ROUTE_DROP_LIMIT then
			break
		end
		local flat = Vector3.new(rootPos.X - cand.Position.X, 0, rootPos.Z - cand.Position.Z)
		if flat.Magnitude <= ROUTE_PULLBACK_STEP then
			local right = rootPart.CFrame.RightVector
			cand = CFrame.new(rootPos.X + right.X * HEAD_CLEARANCE, cand.Position.Y, rootPos.Z + right.Z * HEAD_CLEARANCE)
			break
		end
		cand = CFrame.new(cand.Position + flat.Unit * ROUTE_PULLBACK_STEP)
	end
	local finalFloor = routeFloorAt(cand.Position, params)
	if (not finalFloor or finalFloor < rootFloor - ROUTE_DROP_LIMIT) and typeof(fallback) == "CFrame" then
		local fallbackFloor = routeFloorAt(fallback.Position, params)
		if fallbackFloor and fallbackFloor >= rootFloor - ROUTE_DROP_LIMIT then
			cand = fallback
		end
	end
	local checkedFloor = routeFloorAt(cand.Position, params)
	if checkedFloor then
		local minY = checkedFloor + CARD_HALF_H + WORLD_MARGIN
		if cand.Position.Y < minY then
			cand = CFrame.new(cand.Position.X, minY, cand.Position.Z)
		end
	end
	return finiteCFrame(cand, target)
end

local function hideAllCards()
	for _, c in ipairs(cards) do
		c.gui.Enabled = false
	end
end

-- Pass 62: one companion per party slot and one part per card after any rebuild or overlay close.
local function enforceSingleCards()
	local keep = {}
	local seenId = {}
	local seenSlot = {}
	local unique = {}
	for _, c in ipairs(cards) do
		if c and c.part and type(c.girlId) == "string" and not seenId[c.girlId] and not seenSlot[c.slot] then
			seenId[c.girlId] = true
			seenSlot[c.slot] = true
			keep[c.part] = true
			table.insert(unique, c)
		elseif c then
			if c.gui then
				c.gui.Enabled = false
			end
			if c.part then
				c.part:Destroy()
			end
		end
	end
	cards = unique
	for _, child in ipairs(folder:GetChildren()) do
		if child:IsA("BasePart") and not keep[child] then
			child:Destroy()
		end
	end
end

local function snapCompanionFollow()
	table.clear(smoothed)
	enforceSingleCards()
end

local function rebuildCards()
	hideAllCards()
	for _, c in ipairs(cards) do
		c.part:Destroy()
	end
	for _, child in ipairs(folder:GetChildren()) do
		child:Destroy()
	end
	cards = {}
	table.clear(smoothed)
	local party = partyKey()
	lastParty = table.concat(party, ",")
	for _, id in ipairs(party) do
		local girl = girlById(id)
		if girl and #cards < MAX_CARDS then
			local slot = #cards + 1
			table.insert(cards, makeCard(slot, girl))
		end
	end
	enforceSingleCards()
end

-- Pass 169: cards are built once per party change and art is drawn once, only when the girl's state changes.
local function refreshCardArt()
	for _, c in ipairs(cards) do
		local girl = girlById(c.girlId)
		local holder = c.gui:FindFirstChild("Card holder")
		if girl and holder then
			local rosterRow = CardArt.byId[girl.id]
			girl = CardArt.liveRow(girl, rosterRow)
			local sig = tostring(girl.met) .. "|" .. tostring(girl.bond or 0)
				.. "|" .. tostring(girl.name or "") .. "|" .. tostring(girl.rarity or "")
				.. "|" .. tostring(girl.zoneName or "") .. "|" .. tostring(CardArt.artId(girl))
			sig = sig .. "|" .. tostring(girl.family or "") .. "|" .. tostring(girl.role or "")
				.. "|" .. tostring(girl.crest or "") .. "|" .. tostring(girl.style or "")
				.. "|" .. tostring(girl.ability or "") .. "|" .. tostring(girl.level or "")
				.. "|" .. tostring(girl.familyColour) .. "|" .. tostring(girl.clothColour)
				.. "|" .. tostring(girl.trimColour) .. "|" .. tostring(girl.skinColour)
				.. "|" .. tostring(girl.hairColour) .. "|" .. tostring(girl.eyeColour)
				.. "|" .. tostring(girl.revealed or false)
			if sig ~= c.sig then
				c.sig = sig
				holder:ClearAllChildren()
				CardArt.draw(holder, CardArt.liveRow(girl, CardArt.byId[girl.id]), { met = girl.met, bond = CardArt.bondFraction(girl.bond), count = girl.level })
			end
		end
	end
end

-- Pass 15 round 15: a floating card never sits over a reveal card, the cinema, the Deep Well
-- reveal or an open edge panel. Those overlays own the HUD while they are visible.
local function overlayOpen(): boolean
	local pg = player:FindFirstChild("PlayerGui")
	if not pg then
		return true
	end
	local attrOk, attrEdge = pcall(function()
		return pg:GetAttribute("EdgeMenu")
	end)
	if not attrOk then
		return true
	end
	local edge = pg:GetAttribute("EdgeMenu")
	if type(edge) == "string" and string.find(edge, "%S") then
		return true
	end
	if edge == true or (type(edge) == "number" and edge == edge and edge ~= 0) then
		return true
	end
	if pg:GetAttribute("HG_RevealCardOpen") == true then
		return true
	end
	local revealCard = pg:GetAttribute("HG_RevealCardOpen")
	if revealCard == 1 or revealCard == "true" then
		return true
	end
	if revealCard == "1" or revealCard == "True" then
		return true
	end
	local function talkFlagOpen(): boolean
		local ok, value = pcall(function()
			return pg:GetAttribute("HG_TalkOpen")
		end)
		if not ok then
			return true
		end
		if value == true or value == 1 then
			return true
		end
		if type(value) == "string" then
			local low = string.lower(string.match(value, "^%s*(.-)%s*$") or "")
			return low == "true" or low == "1"
		end
		return false
	end
	if talkFlagOpen() then
		return true
	end
	local function safeReveal(guiName: string, childName: string): boolean
		local ok, value = pcall(function()
			local parent = pg:FindFirstChild(guiName)
			if not parent then
				return false
			end
			local parentOk = (parent:IsA("ScreenGui") and parent.Enabled ~= false) or (parent:IsA("GuiObject") and parent.Visible == true)
			if not parentOk then
				return false
			end
			local child = parent:FindFirstChild(childName)
			return child ~= nil and child:IsA("GuiObject") and child.Visible == true
		end)
		if not ok then
			return true
		end
		return value == true
	end
	local function shown(guiName: string, childName: string): boolean
		local parent = pg:FindFirstChild(guiName)
		if not parent then
			return false
		end
		local parentOk = (parent:IsA("ScreenGui") and parent.Enabled ~= false) or (parent:IsA("GuiObject") and parent.Visible == true)
		if not parentOk then
			return false
		end
		local child = parent:FindFirstChild(childName)
		return child ~= nil and child:IsA("GuiObject") and child.Visible == true
	end
	local function safeShown(guiName: string, childName: string): boolean
		local ok, value = pcall(shown, guiName, childName)
		if not ok then
			return true
		end
		return value == true
	end
	if safeReveal("VillageReveal", "Card") or safeReveal("GirlCards", "Reveal") or safeReveal("DeepWellGui", "Reveal") then
		return true
	end
	if shown("GirlCards", "Collection") then
		return true
	end
	if safeShown("GirlCards", "Collection") then
		return true
	end
	if shown("VillageReveal", "Card") then
		return true
	end
	if shown("GirlCards", "Reveal") then
		return true
	end
	if shown("DeepWellGui", "Reveal") then
		return true
	end
	if safeShown("HG_TalkScreen", "HG_TalkBox") then
		return true
	end
	local talkOpen = nil
	local talkOk = pcall(function()
		talkOpen = pg:GetAttribute("HG_TalkOpen")
	end)
	if not talkOk then
		return true
	end
	if talkOpen == true or talkOpen == 1 or talkOpen == "true" or talkOpen == "1" or talkOpen == "True" then
		return true
	end
	if talkFlagOpen() then
		return true
	end
	return false
end

-- Pass 60: B may toggle the cards during a reveal, but the reveal still hides them until it ends.
local function revealOverlayOpen(): boolean
	local pg = player:FindFirstChild("PlayerGui")
	if not pg then
		return false
	end
	if pg:GetAttribute("HG_RevealCardOpen") == true then
		return true
	end
	local girlCards = pg:FindFirstChild("GirlCards")
	if girlCards then
		local reveal = girlCards:FindFirstChild("Reveal")
		if reveal and reveal:IsA("GuiObject") and reveal.Visible == true then
			return true
		end
	end
	return false
end

local function cardsVisible()
	return cardsOn and not overlayOpen()
end

local function applyCardVisibility()
	local show = cardsOn and not overlayOpen()
	show = show and cardsVisible()
	local limit = cardViewportSlots()
	for i, c in ipairs(cards) do
		c.gui.Enabled = show and i <= limit
	end
end

-- ---------------------------------------------------------------- refresh
-- Pass 11 round 20: a push already carries fresh state, so redraw it without a second State call.
local function redraw()
	sanitizeState()
	local key = table.concat(partyKey(), ",")
	local wanted = partyKey()
	local valid = 0
	for _, id in ipairs(wanted) do if girlById(id) then valid += 1 end end
	if key ~= lastParty or #cards ~= valid or #cards == 0 then
		rebuildCards()
	end
	enforceSingleCards()
	refreshCardArt()
	local show = cardsOn and not overlayOpen()
	show = show and cardsVisible()
	for i, c in ipairs(cards) do
		c.gui.Enabled = show
		if i > cardViewportLimit() then
			c.gui.Enabled = false
		end
	end
	applyCardVisibility()
end

local function refresh()
	local ok, fresh = pcall(function()
		return StateFn:InvokeServer()
	end)
	if ok and type(fresh) == "table" then
		state = fresh
		if type(state.girls) ~= "table" then state.girls = {} end
		if type(state.party) ~= "table" then state.party = {} end
	end
	redraw()
end

-- ---------------------------------------------------------------- keys
UserInputService.InputBegan:Connect(function(input, processed)
	if processed or UserInputService:GetFocusedTextBox() ~= nil then
		return
	end
	if input.KeyCode == Enum.KeyCode.B then
		if overlayOpen() and not revealOverlayOpen() then
			return
		end
		cardsOn = not cardsOn
		if cardsOn then
			-- Pass 62: snap the returned companion to her slot instead of sliding from a stale hidden position.
			table.clear(smoothed)
		end
		local show = cardsOn and not overlayOpen()
		show = show and cardsVisible()
		for i, c in ipairs(cards) do
			c.gui.Enabled = show
			if i > cardViewportLimit() then
				c.gui.Enabled = false
			end
		end
		applyCardVisibility()
		print(string.format("[Companions] floating cards %s", cardsOn and "on" or "off"))
	end
end)

changedEvent.OnClientEvent:Connect(function(fresh)
	if type(fresh) == "table" then
		state = fresh
		if type(state.girls) ~= "table" then state.girls = {} end
		if type(state.party) ~= "table" then state.party = {} end
	end
	local redrawOk, redrawErr = pcall(redraw)
	if not redrawOk then
		print("[Companions] changed refresh skipped: " .. tostring(redrawErr))
	end
	applyCardVisibility()
end)

if revealEvent then
	revealEvent.OnClientEvent:Connect(function(fresh, girlId)
		if type(fresh) == "table" then
			state = fresh
			if type(state.girls) ~= "table" then state.girls = {} end
			if type(state.party) ~= "table" then state.party = {} end
		end
		local redrawOk, redrawErr = pcall(redraw)
		if not redrawOk then
			print("[Companions] reveal refresh skipped: " .. tostring(redrawErr))
		end
		applyCardVisibility()
	end)
end

player.CharacterAdded:Connect(function()
	spawnToken += 1
	local token = spawnToken
	lastRootPos = nil
	lastRiding = false
	lastMovePos = nil
	stillFor = 0
	table.clear(smoothed)
	task.wait(0.6)
	if token ~= spawnToken then
		return
	end
	table.clear(smoothed)
	refresh()
	enforceSingleCards()
	snapCompanionFollow()
	applyCardVisibility()
end)

player.CharacterRemoving:Connect(function()
	spawnToken += 1
	table.clear(smoothed)
	hideAllCards()
	enforceSingleCards()
	lastRootPos = nil
	lastRiding = false
	lastMovePos = nil
	stillFor = 0
end)

pcall(function()
	workspace:GetAttributeChangedSignal("HG_Zone"):Connect(function()
		table.clear(smoothed)
		snapCompanionFollow()
		lastRootPos = nil
	end)
end)

pcall(function()
	player:GetAttributeChangedSignal("BETA_TravelState"):Connect(function()
		table.clear(smoothed)
		snapCompanionFollow()
		lastRootPos = nil
	end)
end)

pcall(function()
	player:GetAttributeChangedSignal("BETA_TravelAt"):Connect(function()
		table.clear(smoothed)
		snapCompanionFollow()
		lastRootPos = nil
		lastMovePos = nil
		stillFor = 0
	end)
end)

pcall(function()
	player:GetAttributeChangedSignal("BETA_TravelNote"):Connect(function()
		table.clear(smoothed)
		snapCompanionFollow()
		lastRootPos = nil
		lastMovePos = nil
		stillFor = 0
	end)
end)

-- ---------------------------------------------------------------- the trail
task.spawn(function()
	lastParty = ""
	refresh()
	local t0 = os.clock()
	RunService.RenderStepped:Connect(function(dt)
		if typeof(dt) ~= "number" or dt ~= dt then
			dt = 0
		end
		dt = math.clamp(dt, 0, 0.25)
		local overlay = overlayOpen()
		if overlay ~= lastOverlay then
			lastOverlay = overlay
			table.clear(smoothed)
		end
		local show = cardsOn and not overlayOpen()
		show = show and cardsVisible()
		for i, c in ipairs(cards) do
			if c.gui.Enabled ~= show then
				c.gui.Enabled = show
			end
			if i > cardViewportLimit() then
				c.gui.Enabled = false
			end
		end
		local slotLimit = cardViewportSlots()
		for i, c in ipairs(cards) do
			if i <= slotLimit and show and not c.gui.Enabled then
				c.gui.Enabled = true
			elseif i > slotLimit and c.gui.Enabled then
				c.gui.Enabled = false
			end
		end
		if not show then
			return
		end
		local r = root()
		if not r then
			hideAllCards()
			return
		end
		local t = os.clock() - t0
		local rootPos = r.Position
		if lastRootPos and (rootPos - lastRootPos).Magnitude > ZONE_SNAP_DISTANCE then
			snapCompanionFollow()
		end
		lastRootPos = rootPos
		local riding = isRiding(r)
		if riding ~= lastRiding then
			lastRiding = riding
			table.clear(smoothed)
		end
		local moved = STILL_EPSILON + 1
		if lastMovePos then
			moved = (rootPos - lastMovePos).Magnitude
		end
		if moved <= STILL_EPSILON then
			stillFor += dt
		else
			stillFor = 0
		end
		lastMovePos = rootPos
		local settled = stillFor >= IDLE_SETTLE_SECONDS
		-- the card breathes, and only a met girl's card does
		for i, c in ipairs(cards) do
			local girl = girlById(c.girlId)
			if girl and girl.met then
				local breathe = 1 + math.sin(t * 1.1 + i) * 0.012
				c.gui.Size = UDim2.fromScale(CARD_W_SCALE * breathe, CARD_H_SCALE * breathe)
			elseif girl then
				c.gui.Size = UDim2.fromScale(CARD_W_SCALE, CARD_H_SCALE)
			end
		end
		local placed = {}
		for i, c in ipairs(cards) do
			local target = r.CFrame * offsetFor(i)
			local camera = workspace.CurrentCamera
			target = r.CFrame * viewportOffset(i, camera and camera.ViewportSize.X or 1280)
			local bob = CFrame.new(0, if settled then 0 else math.sin(t * 1.5 + i) * 0.12, 0)
			target = target * bob
			target = companionSlotCFrame(r, i) or target
			target = finiteCFrame(target, r.CFrame * offsetFor(1))
			if not target then
				target = companionSlotCFrame(r, 1) or target
			end
			target = clearCompanionCFrame(r, target)
			target = partySpacingCFrame(r, target, i, placed)
			target = clearCompanionCFrame(r, target)
			target = stairClearCFrame(r, target)
			target = rideAsideCFrame(r, target, i, riding)
			target = avoidNpcCFrame(r, target, t0 + t)
			target = partySpacingCFrame(r, target, i, placed)
			target = routeGuardCFrame(r, target, smoothed[c.slot])
			target = stairClearCFrame(r, target)
			table.insert(placed, target)
			local now = smoothed[c.slot]
			if not now or settled then
				now = target
			else
				-- a slow lerp gives the card its lag and its turn as the player runs
				local followRate = if riding then RIDE_FOLLOW_RATE else FOLLOW_RATE
				if followRate == FOLLOW_RATE then
					now = now:Lerp(target, math.clamp(dt * 9, 0, 1))
				else
					now = now:Lerp(target, math.clamp(dt * followRate, 0, 1))
				end
			end
			now = finiteCFrame(now, target)
			smoothed[c.slot] = now
			c.part.CFrame = uprightCFrame(now)
		end
	end)
	print(string.format("[Companions] %d floating cards, cards %s", #cards, cardsOn and "on" or "off"))
end)
