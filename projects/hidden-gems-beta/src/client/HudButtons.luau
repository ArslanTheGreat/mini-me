--!nonstrict
-- StarterPlayerScripts/BetaClient/HudButtons
-- Pass 127: the bottom row buttons that had nothing behind them.
--   GEMS  opens a panel that lists the gems this player really holds (the saved core list)
--   SHOP  opens the shop and buys with shards through ShopRemotes.Buy
--   TOOLS opens the tool strip; tapping a tool puts it in the hand
--   PARTY and MAP are not built, so they are drawn disabled with a label that says so, not left looking live
-- Every panel closes with its own CLOSE button, and one panel is open at a time.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")
local snipe = gui:WaitForChild("SnipeHud", 30)
local CloseButton = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CloseButton"))

if not snipe then
	return "HudButtons: no SnipeHud"
end

local KNOWN_TOOLS = { "pickaxe", "sack", "lantern", "spyglass", "shield", "bandage" }

local panels = {}
local openName = nil

local function corner(parent, radius)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, radius or 12)
	c.Parent = parent
	return c
end

local function closeAll()
	for name, panel in pairs(panels) do
		panel.Visible = false
	end
	local owned = openName
	openName = nil
	if owned and gui:GetAttribute("EdgeMenu") == owned then
		gui:SetAttribute("EdgeMenu", nil)
	end
end

local function fitPanel(panel, size)
	local camera = workspace.CurrentCamera
	local vh = camera and camera.ViewportSize.Y or 720
	local height = math.min(size.Y, math.max(220, vh - 16))
	local area = snipe.AbsoluteSize
	if area.Y > 80 and height > area.Y - 4 then
		height = area.Y - 4
	end
	panel.Size = UDim2.fromOffset(size.X, height)
end

local function panelFor(name, size)
	if panels[name] then
		return panels[name]
	end
	local panel = Instance.new("Frame")
	panel.Name = "HG_" .. name
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Position = UDim2.fromScale(0.5, 0.5)
	panel.Size = UDim2.fromOffset(size.X, size.Y)
	panel:SetAttribute("BaseW", size.X)
	panel:SetAttribute("BaseH", size.Y)
	fitPanel(panel, size)
	panel.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
	panel.BackgroundTransparency = 0.03
	panel.Visible = false
	panel.Parent = snipe
	corner(panel, 12)
	local st = Instance.new("UIStroke")
	st.Color = Color3.fromRGB(186, 146, 84)
	st.Parent = panel

	local title = Instance.new("TextLabel")
	title.Name = "Title"
	title.BackgroundTransparency = 1
	title.Position = UDim2.fromOffset(14, 8)
	title.Size = UDim2.new(1, -70, 0, 24)
	title.Font = Enum.Font.BuilderSansBold
	title.TextSize = 16
	title.TextScaled = false
	title.TextXAlignment = Enum.TextXAlignment.Left
	title.TextColor3 = Color3.fromRGB(246, 240, 230)
	title.Text = name
	title.Parent = panel

	local body = Instance.new("Frame")
	body.Name = "Body"
	body.BackgroundTransparency = 1
	body.Position = UDim2.fromOffset(14, 38)
	body.Size = UDim2.new(1, -28, 1, -84)
	body.Parent = panel

	-- Pass 144: the one close button, 100 x 26 in the top right corner, from Shared/CloseButton
	local close = CloseButton.make(panel)
	close.Activated:Connect(function()
		panel.Visible = false
		if openName == name then
			openName = nil
		end
		if gui:GetAttribute("EdgeMenu") == name then
			gui:SetAttribute("EdgeMenu", nil)
		end
	end)

	panels[name] = panel
	return panel
end

local function show(name, size)
	local panel = panelFor(name, size)
	if openName == name and panel.Visible then
		panel.Visible = false
		openName = nil
		if gui:GetAttribute("EdgeMenu") == name then
			gui:SetAttribute("EdgeMenu", nil)
		end
		return panel
	end
	closeAll()
	fitPanel(panel, size)
	panel.Visible = true
	openName = name
	gui:SetAttribute("EdgeMenu", name)
	return panel
end

-- keep the panel open and redraw it. show() toggles, so a redraw after a buy closed the shop by itself.
local function refresh(name, size)
	local panel = panelFor(name, size)
	closeAll()
	fitPanel(panel, size)
	panel.Visible = true
	openName = name
	gui:SetAttribute("EdgeMenu", name)
	return panel
end

local function row(parent, y, height, label, note, action, tint)
	local b = Instance.new("TextButton")
	b.Name = label
	b.Position = UDim2.fromOffset(0, y)
	b.Size = UDim2.new(1, 0, 0, height)
	b.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	b.Text = ""
	b.AutoButtonColor = false
	b.Parent = parent
	corner(b, 10)
	local st = Instance.new("UIStroke")
	st.Color = tint or Color3.fromRGB(186, 146, 84)
	st.Thickness = 1.2
	st.Parent = b
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.Position = UDim2.fromOffset(12, 6)
	t.Size = UDim2.new(1, -24, 0, 22)
	t.Font = Enum.Font.BuilderSansBold
	t.TextSize = 16
	t.TextScaled = false
	t.TextTruncate = Enum.TextTruncate.AtEnd
	t.TextXAlignment = Enum.TextXAlignment.Left
	t.TextColor3 = tint or Color3.fromRGB(246, 240, 230)
	t.Text = label
	t.Parent = b
	local n = Instance.new("TextLabel")
	n.BackgroundTransparency = 1
	n.Position = UDim2.fromOffset(12, 28)
	n.Size = UDim2.new(1, -24, 0, 18)
	n.Font = Enum.Font.BuilderSans
	n.TextSize = 12
	n.TextScaled = false
	n.TextTruncate = Enum.TextTruncate.AtEnd
	n.TextXAlignment = Enum.TextXAlignment.Left
	n.TextColor3 = Color3.fromRGB(214, 201, 176)
	n.Text = note or ""
	n.Parent = b
	if action then
		b.Activated:Connect(action)
	end
	return b
end

local function clearBody(panel)
	local body = panel:FindFirstChild("Body")
	for _, child in ipairs(body:GetChildren()) do
		child:Destroy()
	end
	return body
end

-- ---------------------------------------------------------------- gems
-- PASS 181: GEMS is its own panel. The bag holds the tools and the equipment; the gems live here, in two
-- short groups: fragments by type, and full gems (the cores a player calls Gemkin) by tier and grade.
-- One tap on a full gem opens the Gemkin screen that already exists. Look only: nothing is spent here.
local GEM_SIZE = Vector2.new(296, 412)
local PROFILE_SIZE = Vector2.new(296, 430)

local function caption(parent, y, text)
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.Position = UDim2.fromOffset(2, y)
	t.Size = UDim2.new(1, -4, 0, 16)
	t.Font = Enum.Font.BuilderSansBold
	t.TextSize = 12
	t.TextColor3 = Color3.fromRGB(186, 146, 84)
	t.TextXAlignment = Enum.TextXAlignment.Left
	t.TextYAlignment = Enum.TextYAlignment.Center
	t.Text = text
	t.Parent = parent
	return t
end

local function chip(parent, column, y, label, value)
	local f = Instance.new("Frame")
	f.Name = "Chip"
	f.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	f.BorderSizePixel = 0
	f.Position = UDim2.new(column * 0.5, if column == 1 then 4 else 0, 0, y)
	f.Size = UDim2.new(0.5, -4, 0, 26)
	f.Parent = parent
	corner(f, 8)
	local l = Instance.new("TextLabel")
	l.BackgroundTransparency = 1
	l.Position = UDim2.fromOffset(8, 0)
	l.Size = UDim2.new(1, -44, 1, 0)
	l.Font = Enum.Font.BuilderSans
	l.TextSize = 12
	l.TextScaled = false
	l.TextTruncate = Enum.TextTruncate.AtEnd
	l.TextXAlignment = Enum.TextXAlignment.Left
	l.TextYAlignment = Enum.TextYAlignment.Center
	l.TextColor3 = Color3.fromRGB(214, 201, 176)
	l.Text = label
	l.Parent = f
	local v = Instance.new("TextLabel")
	v.BackgroundTransparency = 1
	v.AnchorPoint = Vector2.new(1, 0)
	v.Position = UDim2.new(1, -8, 0, 0)
	v.Size = UDim2.fromOffset(32, 26)
	v.Font = Enum.Font.BuilderSansBold
	v.TextSize = 13
	v.TextXAlignment = Enum.TextXAlignment.Right
	v.TextYAlignment = Enum.TextYAlignment.Center
	v.TextColor3 = Color3.fromRGB(246, 240, 230)
	v.Text = tostring(value)
	v.Parent = f
	return f
end

local drawGemProfile

-- PASS 182: the Gemkin list and her card face. Both come from tables the game already has.
local function gemkinList()
	local remotes = ReplicatedStorage:FindFirstChild("ShopRemotes")
	local fn = remotes and remotes:FindFirstChild("Gemkin")
	if not fn then
		return nil
	end
	local ok, answer = pcall(function()
		return fn:InvokeServer()
	end)
	if not ok or type(answer) ~= "table" then
		return nil
	end
	return answer.gemkin or {}
end

-- her card art lives in GemkinData. Two of its three rows use a role id instead of her roster id, so the
-- lookup falls back to her name. Other girls use their roster colours for crystal art.
local function gemkinData(id)
	local shared = ReplicatedStorage:FindFirstChild("Shared")
	local data = shared and shared:FindFirstChild("GemkinData")
	if not data then
		return nil
	end
	local ok, G = pcall(require, data)
	if not ok or type(G) ~= "table" or type(G.byId) ~= "table" then
		return nil
	end
	local row = G.byId[id]
	if row then
		return row
	end
	local rosterLeaf = shared:FindFirstChild("Roster")
	if not rosterLeaf then
		return nil
	end
	local ok2, R = pcall(require, rosterLeaf)
	if not ok2 or type(R) ~= "table" or type(R.byId) ~= "table" or not R.byId[id] then
		return nil
	end
	local herName = R.byId[id].name
	for _, entry in pairs(G.byId) do
		if type(entry) == "table" and entry.name == herName then
			return entry
		end
	end
	return R.byId[id]
end

-- Round 19: cardFace ids in GemkinData are Decal assets and do not draw in an ImageLabel.
-- The painted pictures live in Shared.CardArtIds; map the two role ids to their roster girl.
local GEMKIN_PICTURE = { miner = "mica", mica = "mica", fighter = "pip", pip = "pip" }

local function gemkinPicture(id, art)
	local shared = ReplicatedStorage:FindFirstChild("Shared")
	local leaf = shared and shared:FindFirstChild("CardArtIds")
	if not leaf then
		return nil
	end
	local ok, ids = pcall(require, leaf)
	if not ok or type(ids) ~= "table" then
		return nil
	end
	local key = if type(id) == "string" then id else nil
	if not key and type(art) == "table" and type(art.id) == "string" then
		key = art.id
	end
	if key == nil then
		return nil
	end
	key = GEMKIN_PICTURE[key] or key
	local asset = ids[key]
	if type(asset) == "string" and asset ~= "" then
		return asset
	end
	if type(asset) == "number" and asset > 0 then
		return tostring(asset)
	end
	return nil
end

local function gemkinTier(id)
	local shared = ReplicatedStorage:FindFirstChild("Shared")
	local roster = shared and shared:FindFirstChild("Roster")
	if not roster then
		return nil
	end
	local ok, R = pcall(require, roster)
	if not ok or type(R) ~= "table" or type(R.byId) ~= "table" then
		return nil
	end
	local row = R.byId[id]
	if not row then
		return nil
	end
	return R.tierRank and R.tierRank[row.rarity] or nil
end

local function percent(x)
	return math.floor((tonumber(x) or 0) * 100 + 0.5)
end

-- Texture-free bag icon and profile art. Only the open profile needs lettering.
local function crystalCard(parent, girl, compact)
	if not girl or not girl.mining then return end
	local p = girl.mining
	local tint = girl.trimColour:Lerp(girl.eyeColour, 0.35)
	local light = tint:Lerp(Color3.fromRGB(255,239,201), 0.55)
	parent.BackgroundColor3 = Color3.new(1,1,1)
	local wash = Instance.new("UIGradient")
	wash.Color = ColorSequence.new(tint:Lerp(Color3.fromRGB(25,20,25),0.4), Color3.fromRGB(23,20,26))
	wash.Rotation = 18
	wash.Parent = parent
	local function facet(x, y, size, angle)
		local gem = Instance.new("Frame")
		gem.Name = "Crystal"
		gem.AnchorPoint = Vector2.new(0.5,0.5)
		gem.Position = UDim2.fromOffset(x,y)
		gem.Size = UDim2.fromOffset(size,size)
		gem.Rotation = angle
		gem.BorderSizePixel = 0
		gem.BackgroundColor3 = Color3.new(1,1,1)
		local cut = Instance.new("UIGradient")
		cut.Color = ColorSequence.new({
			ColorSequenceKeypoint.new(0,Color3.fromRGB(255,244,221)),
			ColorSequenceKeypoint.new(0.49,light),
			ColorSequenceKeypoint.new(0.5,girl.clothColour:Lerp(tint,0.55)),
			ColorSequenceKeypoint.new(1,tint)})
		cut.Parent = gem
		gem.Parent = parent
	end
	if compact then
		facet(18,18,18,45)
		return
	end
	facet(28,78,19,30)
	facet(69,74,24,60)
	facet(48,58,43,45)
	facet(76,29,6,45)
	facet(23,37,4,45)
	local function caption(value, y, height, colour)
		local label = Instance.new("TextLabel")
		label.BackgroundTransparency = 1
		label.Position = UDim2.fromOffset(100,y)
		label.Size = UDim2.new(1,-112,0,height)
		label.TextXAlignment = Enum.TextXAlignment.Left
		label.TextColor3 = colour
		label.Font = Enum.Font.BuilderSansBold
		label.TextScaled = true
		label.Text = value
		label.Parent = parent
	end
	caption(string.upper(p.role),27,13,light)
	caption(girl.name,48,23,Color3.fromRGB(255,245,225))
	caption(p.mineral,79,17,light)
end

local function scroller(body)
	local scroll = Instance.new("ScrollingFrame")
	scroll.Name = "Scroll"
	scroll.BackgroundTransparency = 1
	scroll.BorderSizePixel = 0
	scroll.Position = UDim2.fromOffset(0, 0)
	scroll.Size = UDim2.fromScale(1, 1)
	scroll.ScrollBarThickness = 6
	scroll.ScrollBarImageColor3 = Color3.fromRGB(186, 146, 84)
	scroll.CanvasSize = UDim2.new()
	scroll.Parent = body
	return scroll
end

-- one full-gem row: her card face, her name, the copies in the bag
local function gemkinRow(parent, y, entry, onTap)
	local b = Instance.new("TextButton")
	b.Name = "Gem_" .. tostring(entry.id)
	b.Position = UDim2.fromOffset(0, y)
	b.Size = UDim2.new(1, 0, 0, 52)
	b.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	b.Text = ""
	b.AutoButtonColor = false
	b.Parent = parent
	corner(b, 10)
	local st = Instance.new("UIStroke")
	st.Color = Color3.fromRGB(186, 146, 84)
	st.Thickness = 1.2
	st.Parent = b
	local disc = Instance.new("Frame")
	disc.Name = "Face"
	disc.Position = UDim2.fromOffset(8, 8)
	disc.Size = UDim2.fromOffset(36, 36)
	disc.BackgroundColor3 = Color3.fromRGB(38, 34, 40)
	disc.BorderSizePixel = 0
	disc.Parent = b
	corner(disc, 18)
	local art = gemkinData(entry.id)
	local picture = gemkinPicture(entry.id, art)
	if picture then
		local image = Instance.new("ImageLabel")
		image.Name = "Art"
		image.Size = UDim2.fromScale(1, 1)
		image.BackgroundTransparency = 1
		image.ScaleType = Enum.ScaleType.Crop
		image.Image = "rbxassetid://" .. tostring(picture)
		image.Parent = disc
		corner(image, 18)
	elseif art and art.cardFace then
		local image = Instance.new("ImageLabel")
		image.Name = "Art"
		image.Size = UDim2.fromScale(1, 1)
		image.BackgroundTransparency = 1
		image.ScaleType = Enum.ScaleType.Crop
		image.Image = "rbxassetid://" .. tostring(art.cardFace)
		image.Parent = disc
		corner(image, 18)
	else
		crystalCard(disc, art, true)
	end
	local name = Instance.new("TextLabel")
	name.Name = "Name"
	name.BackgroundTransparency = 1
	name.Position = UDim2.fromOffset(54, 6)
	name.Size = UDim2.new(1, -62, 0, 20)
	name.Font = Enum.Font.BuilderSansBold
	name.TextSize = 14
	name.TextXAlignment = Enum.TextXAlignment.Left
	name.TextTruncate = Enum.TextTruncate.AtEnd
	name.TextColor3 = Color3.fromRGB(246, 240, 230)
	name.Text = tostring(entry.name or entry.id)
	name.Parent = b
	local note = Instance.new("TextLabel")
	note.Name = "Note"
	note.BackgroundTransparency = 1
	note.Position = UDim2.fromOffset(54, 26)
	note.Size = UDim2.new(1, -62, 0, 16)
	note.Font = Enum.Font.BuilderSans
	note.TextSize = 12
	note.TextXAlignment = Enum.TextXAlignment.Left
	note.TextTruncate = Enum.TextTruncate.AtEnd
	note.TextColor3 = Color3.fromRGB(214, 201, 176)
	local copies = entry.copies or 0
	note.Text = string.format("%d %s  -  level %d  -  tap for her profile", copies, if copies == 1 then "copy" else "copies", entry.level or 0)
	note.Parent = b
	if onTap then
		b.Activated:Connect(onTap)
	end
	return b
end

local function drawGems()
	-- one panel at a time: a tap on GEMS puts the bag away first
	local pg = game:GetService("Players").LocalPlayer:FindFirstChild("PlayerGui")
	if pg and pg:GetAttribute("EdgeMenu") and _G.HG_openBag then
		_G.HG_openBag()
	end
	local panel = show("GEMS", GEM_SIZE)
	local body = clearBody(panel)
	local scroll = scroller(body)
	local remotes = ReplicatedStorage:FindFirstChild("ShopRemotes")
	local fn = remotes and remotes:FindFirstChild("Gems")
	local list = nil
	if fn then
		local ok, result = pcall(function()
			return fn:InvokeServer()
		end)
		if ok then
			list = result
		end
	end
	if type(list) ~= "table" then
		row(scroll, 0, 46, "Gems did not answer", "The shop service is not up yet", nil, Color3.fromRGB(200, 120, 120))
		scroll.CanvasSize = UDim2.new(0, 0, 0, 52)
		print("[Gems] list opened: no answer from the shop service")
		return panel
	end
	local shards = tonumber(list.shards) or 0
	local fragments = if type(list.fragments) == "table" then list.fragments else {}
	local gems = if type(list.gems) == "table" then list.gems else {}
	row(scroll, 0, 46, string.format("Shards: %d", shards), "shard wallet", nil, Color3.fromRGB(140, 235, 200))
	local y = 52
	caption(scroll, y, "FRAGMENTS")
	y += 18
	local kinds = {}
	for family, count in pairs(fragments) do
		if type(family) == "string" and type(count) == "number" and count > 0 then
			table.insert(kinds, { name = family, count = count })
		end
	end
	table.sort(kinds, function(a, b)
		return a.name < b.name
	end)
	if #kinds == 0 then
		row(scroll, y, 46, "No fragments yet", "one drops when a seam is cut", nil, Color3.fromRGB(150, 160, 176))
		y += 48
	else
		for index, kind in ipairs(kinds) do
			if index > 6 then
				break
			end
			local column = (index - 1) % 2
			local line = math.floor((index - 1) / 2)
			chip(scroll, column, y + line * 30, kind.name, kind.count)
		end
		y += math.ceil(math.min(#kinds, 6) / 2) * 30
	end
	caption(scroll, y, "FULL GEMS  -  tap one")
	y += 18
	local owned = gemkinList()
	if owned == nil then
		row(scroll, y, 46, "Gemkin did not answer", "the shop service is not up yet", nil, Color3.fromRGB(200, 120, 120))
		y += 48
	elseif #owned == 0 then
		row(scroll, y, 46, "No full gems yet", "cut a core to make one", nil, Color3.fromRGB(150, 160, 176))
		y += 48
	else
		for index = 1, #owned do
			local entry = owned[index]
			gemkinRow(scroll, y, entry, function()
				drawGemProfile(entry.id, entry)
			end)
			y += 56
		end
	end
	if #gems > 0 then
		row(scroll, y, 20, string.format("%d gems in the bag to cut", #gems), "", nil, Color3.fromRGB(150, 160, 176))
		y += 24
	end
	scroll.CanvasSize = UDim2.new(0, 0, 0, y + 6)
	local names = {}
	for _, entry in ipairs(owned or {}) do
		local copies = entry.copies or 0
		table.insert(names, string.format("%s %s %d level %d", tostring(entry.name), if copies == 1 then "copy" else "copies", copies, entry.level or 0))
	end
	print(string.format("[Gems] list opened: shards %d, %d fragment kinds, %d Gemkin [%s], %d gems to cut",
		shards, #kinds, #(owned or {}), table.concat(names, "; "), #gems))
	return panel
end

-- PASS 182: her enlarged profile. Picture, name, then short number lines, then UPGRADE and BACK.
-- The lines sit in a scroller, so a narrow phone scrolls instead of shrinking the text under 11 px.
drawGemProfile = function(id, entry)
	entry = entry or {}
	local panel = show("GEMPROFILE", PROFILE_SIZE)
	if _G.HG_closeGemkin then
		_G.HG_closeGemkin()
	end
	local body = clearBody(panel)
	panel:SetAttribute("GemkinId", tostring(id))
	local title = panel:FindFirstChild("Title")
	if title then
		title.Text = "GEMKIN"
	end
	local art = gemkinData(id)
	local banner = Instance.new("Frame")
	banner.Name = "Art"
	banner.Size = UDim2.new(1, 0, 0, 128)
	banner.BackgroundColor3 = Color3.fromRGB(32, 28, 34)
	banner.BorderSizePixel = 0
	banner.Parent = body
	corner(banner, 10)
	local picture = gemkinPicture(id, art)
	if picture then
		local image = Instance.new("ImageLabel")
		image.Name = "Art"
		image.Size = UDim2.fromScale(1, 1)
		image.BackgroundTransparency = 1
		image.ScaleType = Enum.ScaleType.Crop
		image.Image = "rbxassetid://" .. tostring(picture)
		image.Parent = banner
		corner(image, 10)
	elseif art and art.cardFace then
		local image = Instance.new("ImageLabel")
		image.Name = "Art"
		image.Size = UDim2.fromScale(1, 1)
		image.BackgroundTransparency = 1
		image.ScaleType = Enum.ScaleType.Crop
		image.Image = "rbxassetid://" .. tostring(art.cardFace)
		image.Parent = banner
		corner(image, 10)
	else
		crystalCard(banner, art, false)
	end
	local name = Instance.new("TextLabel")
	name.Name = "GemkinName"
	name.BackgroundTransparency = 1
	name.Position = UDim2.fromOffset(0, 134)
	name.Size = UDim2.new(1, 0, 0, 22)
	name.Font = Enum.Font.BuilderSansBold
	name.TextSize = 16
	name.TextXAlignment = Enum.TextXAlignment.Left
	name.TextTruncate = Enum.TextTruncate.AtEnd
	name.TextColor3 = Color3.fromRGB(246, 240, 230)
	name.Text = tostring(entry.name or (art and art.name) or id)
	name.Parent = body
	local scroll = Instance.new("ScrollingFrame")
	scroll.Name = "Lines"
	scroll.BackgroundTransparency = 1
	scroll.BorderSizePixel = 0
	scroll.Position = UDim2.fromOffset(0, 160)
	scroll.Size = UDim2.new(1, 0, 1, -160 - 52)
	scroll.ScrollBarThickness = 6
	scroll.ScrollBarImageColor3 = Color3.fromRGB(186, 146, 84)
	scroll.CanvasSize = UDim2.new()
	scroll.Parent = body
	local lines = {
		{ string.format("Grade %s  -  tier %s  -  family %s", tostring(entry.grade or (art and art.grade) or "?"), tostring(gemkinTier(id) or "?"), tostring(entry.family or (art and art.family) or "?")), Color3.fromRGB(214, 201, 176) },
		{ string.format("Copies in the bag: %d", entry.copies or 0), Color3.fromRGB(246, 240, 230) },
		{ string.format("Level %d of %d", entry.level or 0, entry.maxLevel or 0), Color3.fromRGB(246, 240, 230) },		-- PASS 183: her real mining rate on this ore map, worked out by the server from her own stats
		{ tostring(entry.cuts or "Mining rate: open the GEMKIN screen for her step"), Color3.fromRGB(140, 235, 200) },
		{ string.format("Each level gives +%d%% mining share and a %d%% shorter seam wait", percent(entry.shareStep), percent(entry.refillStep)), Color3.fromRGB(140, 235, 200) },
		{ string.format("Mining share now: +%d%%", percent(entry.share)), Color3.fromRGB(140, 235, 200) },
		{ string.format("Seam wait now: %d%% shorter", percent(entry.refill)), Color3.fromRGB(140, 235, 200) },
	}
	if entry.cost then
		table.insert(lines, { string.format("Next step costs %d %s, and you hold %d", entry.cost, if entry.cost == 1 then "copy" else "copies", entry.copies or 0), Color3.fromRGB(186, 146, 84) })
	else
		table.insert(lines, { "Top step: there is no step above this one", Color3.fromRGB(186, 146, 84) })
	end
	local y = 0
	for _, line in ipairs(lines) do
		local t = Instance.new("TextLabel")
		t.Name = "Line"
		t.BackgroundTransparency = 1
		t.Position = UDim2.fromOffset(0, y)
		t.Size = UDim2.new(1, -8, 0, 28)
		t.Font = Enum.Font.BuilderSans
		t.TextSize = 12
		t.TextScaled = false
		t.TextWrapped = true
		t.TextXAlignment = Enum.TextXAlignment.Left
		t.TextYAlignment = Enum.TextYAlignment.Top
		t.TextColor3 = line[2]
		t.Text = line[1]
		t.Parent = scroll
		y += 30
	end
	scroll.CanvasSize = UDim2.new(0, 0, 0, y)
	local function bottomButton(text, column, colour, ink, onTap)
		local b = Instance.new("TextButton")
		b.Name = text
		b.AnchorPoint = Vector2.new(0, 1)
		b.Position = UDim2.new(column * 0.5, if column == 1 then 4 else 0, 1, 0)
		b.Size = UDim2.new(0.5, -4, 0, 44)
		b.BackgroundColor3 = colour
		b.AutoButtonColor = false
		b.Font = Enum.Font.BuilderSansBold
		b.TextSize = 13
		b.TextScaled = false
		b.TextColor3 = ink
		b.Text = text
		b.Parent = body
		corner(b, 10)
		if onTap then
			b.Activated:Connect(onTap)
		end
		return b
	end
	local function doUpgrade()
		print(string.format("[Gems] profile %s -> UPGRADE opens the GEMKIN screen", tostring(id)))
		panel.Visible = false
		openName = nil
		local open = _G.HG_openGemkin
		if open then
			open(id)
		end
	end
	local function doBack()
		print(string.format("[Gems] profile %s -> BACK returns to the GEMS list", tostring(id)))
		if _G.HG_closeGemkin then
			_G.HG_closeGemkin()
		end
		drawGems()
	end
	-- the same handlers the two buttons call, named so a Play probe can press them
	_G.HG_profileUpgrade = doUpgrade
	_G.HG_profileBack = doBack
	bottomButton("UPGRADE", 0, Color3.fromRGB(186, 146, 84), Color3.fromRGB(24, 20, 16), doUpgrade)
	bottomButton("BACK", 1, Color3.fromRGB(44, 48, 56), Color3.fromRGB(246, 240, 230), doBack)
	print(string.format("[Gems] profile %s: %s, grade %s, tier %s, copies %d, level %d of %d, share +%d%%, seam wait %d%% shorter",
		tostring(id), tostring(name.Text), tostring(art and art.grade), tostring(gemkinTier(id)), entry.copies or 0,
		entry.level or 0, entry.maxLevel or 0, percent(entry.share), percent(entry.refill)))
	return panel
end

-- the same handler the GEMS button is bound to, named so a Play probe can press it
_G.HG_openGems = drawGems
_G.HG_openGemProfile = drawGemProfile
_G.HG_closePanels = closeAll


-- ---------------------------------------------------------------- shop
-- drawShop(state) draws the answer it was given; with no answer it asks once. A buy hands over the same
-- call's state, so the balance and the tier on screen come from the step that just happened.
local function drawShop(stateOverride)
	local panel = refresh("SHOP", Vector2.new(296, 380))
	local body = clearBody(panel)
	local remotes = ReplicatedStorage:FindFirstChild("ShopRemotes")
	if not remotes then
		row(body, 0, 50, "Shop is not up", "No ShopRemotes in this place", nil, Color3.fromRGB(200, 120, 120))
		return panel
	end
	local stateFn = remotes:FindFirstChild("State")
	local buyFn = remotes:FindFirstChild("Buy")
	local state = stateOverride
	if not state then
		local ok, answer = pcall(function()
			return stateFn:InvokeServer()
		end)
		if ok then
			state = answer
		end
	end
	if not state then
		row(body, 0, 50, "Shop did not answer", "Try again in a moment", nil, Color3.fromRGB(200, 120, 120))
		return panel
	end
	local attributeShards = player:GetAttribute("BETA_Shards")
	row(body, 0, 40, string.format("Shards: %d", state.profileShards or state.shards or 0),
		string.format("attribute %s - spend shards, not gems", tostring(attributeShards)), nil,
		Color3.fromRGB(140, 235, 200))
	row(body, 46, 34, string.format("Pickaxe tier: %d of 8", state.pickAfter or state.pick or 1), "the blade changes", nil,
		Color3.fromRGB(246, 240, 230))
	local y = 86
	for _, item in ipairs(state.items or {}) do
		local priceText = if (item.glimmer or 0) > 0 then string.format("%s - %d shards + %d glimmer", item.name, item.price, item.glimmer) else string.format("%s - %d shards", item.name, item.price)
		row(body, y, 62, priceText, item.note,
			function()
				local bought = buyFn:InvokeServer(item.id)
				if bought and bought.ok then
					print(string.format("[Buttons] SHOP bought %s, shards now %d, tier %d", item.name,
						bought.profileShards or -1, bought.pickAfter or -1))
				else
					print(string.format("[Buttons] SHOP refused %s: %s", item.name, tostring(bought and bought.line)))
				end
				drawShop(bought)
			end, item.canBuy and Color3.fromRGB(246, 240, 230) or Color3.fromRGB(150, 130, 110))
		y += 68
	end
	print(string.format("[Buttons] SHOP drawn: %d items, shards %d, tier %d", #(state.items or {}),
		state.profileShards or state.shards or 0, state.pickAfter or state.pick or 1))
	return panel
end

-- ---------------------------------------------------------------- tools
local function toolsHeld()
	local list = {}
	local bag = player:FindFirstChild("Backpack")
	local char = player.Character
	for _, holder in ipairs({ bag, char }) do
		for _, child in ipairs(holder and holder:GetChildren() or {}) do
			if child:IsA("Tool") then
				table.insert(list, child)
			end
		end
	end
	return list
end

local function drawTools()
	local panel = show("TOOLS", Vector2.new(296, 360))
	local body = clearBody(panel)
	local tools = toolsHeld()
	local seen = {}
	local y = 0
	for _, tool in ipairs(tools) do
		local id = tool:GetAttribute("ToolId") or tool.Name
		if not seen[id] then
			seen[id] = true
			local inHand = tool.Parent == player.Character
			row(body, y, 42, tool.Name, if inHand then "in the hand" else "tap to hold", function()
				-- The server puts it in the hand: a client EquipTool on a row's old instance is dropped.
				local remotes = ReplicatedStorage:FindFirstChild("ToolRemotes")
				local equipFn = remotes and remotes:FindFirstChild("Equip")
				if not equipFn then
					print("[Buttons] TOOLS has no Equip remote")
					return
				end
				local ok, line = pcall(function()
					return equipFn:InvokeServer(id)
				end)
				print(string.format("[Buttons] TOOLS tap %s -> %s", id, if ok then tostring(line) else ("failed: " .. tostring(line))))
				drawTools()
			end, if inHand then Color3.fromRGB(140, 235, 200) else nil)
			y += 48
		end
	end
	local missing = 0
	for _, id in ipairs(KNOWN_TOOLS) do
		if not seen[id] then
			missing += 1
		end
	end
	if missing > 0 then
		row(body, y, 30, string.format("%d of 6 tools not held", missing), "ToolOwn grants them on spawn", nil)
	end
	print(string.format("[Buttons] TOOLS opened: %d tools held", #tools))
	return panel
end

_G.HG_openTools = drawTools

-- ---------------------------------------------------------------- the buttons
local function claim(name)
	local found = snipe:FindFirstChild(name, true)
	if found and found:IsA("TextButton") then
		return found
	end
	return nil
end

local function disable(name, label)
	local btn = claim(name)
	if not btn then
		return false
	end
	-- pass 152: the button keeps its solid plate and its own name, and says SOON over the icon. The old way
	-- wrote "PARTY - SOON" into a 12 px label on a see-through grey plate, and neither word could be read.
	btn:SetAttribute("Soon", true)
	local tag = btn:FindFirstChild("Label")
	if tag and tag:IsA("TextLabel") then
		-- the label already carries the display name; it only loses a little brightness
		tag.TextColor3 = Color3.fromRGB(214, 206, 192)
	end
	btn.Activated:Connect(function()
		print(string.format("[Buttons] %s is disabled on purpose: %s", name, label))
	end)
	return true
end

local function bind(name, action)
	local btn = claim(name)
	if not btn then
		print(string.format("[Buttons] %s button missing", name))
		return false
	end
	btn.Activated:Connect(action)
	return true
end

local field = require((script.Parent :: any).Parent.FieldBag)
bind("GEMS", drawGems)
-- Activated hands the handler an InputObject, so drawShop must be called with no answer, not with that object.
bind("SHOP", function()
	field.open("Gear")
end)

-- PARTY and MAP have no system behind them yet. They say so and look switched off.
disable("PARTY", "PARTY - SOON")
-- pass 169: MAP became RIDE. RideClient owns that button, so nothing is bound to it here.

local camera = workspace.CurrentCamera
if camera then
	camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
		for _, panel in pairs(panels) do
			local bw = panel:GetAttribute("BaseW")
			local bh = panel:GetAttribute("BaseH")
			if type(bw) == "number" and type(bh) == "number" then
				fitPanel(panel, Vector2.new(bw, bh))
			end
		end
	end)
end
print("[Buttons] ready: GEMS, SHOP, TOOLS live; PARTY disabled on purpose; RIDE is RideClient's")
return "HudButtons ready"




