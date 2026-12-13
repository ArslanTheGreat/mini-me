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
	openName = nil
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

	local close = Instance.new("TextButton")
	close.Name = "Close"
	-- 44 x 44 in the top right corner, 6 px inside the panel edge, so a thumb can always reach it
	close.AnchorPoint = Vector2.new(0, 0)
	close.Position = UDim2.new(1, -50, 0, 6)
	close.Size = UDim2.fromOffset(44, 44)
	close.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	close.Font = Enum.Font.BuilderSansBold
	close.TextSize = 12
	close.TextScaled = false
	close.TextColor3 = Color3.fromRGB(246, 240, 230)
	close.Text = "CLOSE"
	close.Parent = panel
	corner(close, 8)
	close.Activated:Connect(function()
		panel.Visible = false
		openName = nil
	end)

	panels[name] = panel
	return panel
end

local function show(name, size)
	local panel = panelFor(name, size)
	if openName == name and panel.Visible then
		panel.Visible = false
		openName = nil
		return panel
	end
	closeAll()
	panel.Visible = true
	openName = name
	return panel
end

-- keep the panel open and redraw it. show() toggles, so a redraw after a buy closed the shop by itself.
local function refresh(name, size)
	local panel = panelFor(name, size)
	closeAll()
	panel.Visible = true
	openName = name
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
local function drawGems()
	local panel = show("GEMS", Vector2.new(296, 320))
	local body = clearBody(panel)
	local remotes = ReplicatedStorage:FindFirstChild("ShopRemotes")
	local list = nil
	if remotes then
		local fn = remotes:FindFirstChild("Gems")
		if fn then
			local ok, result = pcall(function()
				return fn:InvokeServer()
			end)
			if ok then
				list = result
			end
		end
	end
	if not list then
		row(body, 0, 50, "No gem list", "The shop service is not up yet", nil, Color3.fromRGB(200, 120, 120))
		return panel
	end
	local gems = list.gems or {}
	row(body, 0, 44, string.format("%d gems", #gems), string.format("shards held %d", list.shards or 0), nil)
	local y = 52
	for index, gem in ipairs(gems) do
		if index > 5 then
			break
		end
		row(body, y, 40, string.format("Tier %d core - grade %s", gem.tier or 1, gem.grade or "I"),
			string.format("gem %d of %d", index, #gems), nil)
		y += 46
	end
	if #gems == 0 then
		row(body, 52, 44, "No gems yet", "Break a seam three times and cut the core", nil)
	end
	print(string.format("[Buttons] GEMS opened: %d gems, wallet %d", #gems, list.shards or 0))
	return panel
end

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
	row(body, 46, 34, string.format("Pickaxe tier: %d of 5", state.pickAfter or state.pick or 1), "the blade changes", nil,
		Color3.fromRGB(246, 240, 230))
	local y = 86
	for _, item in ipairs(state.items or {}) do
		row(body, y, 62, string.format("%s - %d shards", item.name, item.price), item.note,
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
	btn.BackgroundTransparency = 0.45
	local tag = btn:FindFirstChild("Label")
	if tag and tag:IsA("TextLabel") then
		tag.Text = label
		tag.TextColor3 = Color3.fromRGB(128, 124, 118)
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

bind("GEMS", drawGems)
-- Activated hands the handler an InputObject, so drawShop must be called with no answer, not with that object.
bind("SHOP", function()
	drawShop(nil)
end)

-- PARTY and MAP have no system behind them yet. They say so and look switched off.
disable("PARTY", "PARTY - SOON")
disable("MAP", "MAP - SOON")

print("[Buttons] ready: GEMS, SHOP, TOOLS live; PARTY and MAP disabled on purpose")
return "HudButtons ready"
