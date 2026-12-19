-- BETA. A streamed rock owns one compact meter. No per-frame scanning.
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local TAG = "HG_OreHealth"
local RANGE = 50
local ink = Color3.fromRGB(24,23,32)
local ivory = Color3.fromRGB(255,244,208)
local colors = {Color3.fromRGB(106,220,179),Color3.fromRGB(96,201,233),Color3.fromRGB(170,151,247),Color3.fromRGB(246,182,77),Color3.fromRGB(252,130,125)}
local roman = {"I","II","III","IV","V"}

local function box(parent,name,pos,size,color)
	local r = Instance.new("Frame")
	r.Name, r.Position, r.Size = name,pos,size
	r.BorderSizePixel, r.BackgroundColor3 = 0,color
	r.Parent = parent
	Instance.new("UICorner",r).CornerRadius = UDim.new(0,4)
	return r
end

local function meter(m, part)
	local gui = Instance.new("BillboardGui")
	gui.Name,gui.MaxDistance,gui.LightInfluence = TAG,RANGE,0
	gui.AlwaysOnTop = false
	gui.Size = UDim2.fromOffset(116,32)
	local cf,size = m:GetBoundingBox()
	local top = math.max(part.Position.Y + .8, cf.Y + size.Y/2)
	gui.StudsOffsetWorldSpace = Vector3.new(0,math.clamp(top-part.Position.Y+.95,1.55,8),0)
	local panel = box(gui,"Frame",UDim2.fromOffset(2,3),UDim2.fromOffset(112,26),ink)
	panel.BackgroundTransparency = .08
	local edge = Instance.new("UIStroke",panel)
	edge.Color,edge.Transparency = Color3.fromRGB(221,192,136),.32
	local badge = Instance.new("TextLabel")
	badge.Name = "Grade"
	badge.Size,badge.Position = UDim2.fromOffset(21,15),UDim2.fromOffset(4,0)
	badge.BackgroundTransparency = 1
	badge.TextSize,badge.Font = 11,Enum.Font.GothamBold
	badge.Parent = panel
	local divider = box(panel,"Divider",UDim2.fromOffset(26,3),UDim2.fromOffset(1,10),ivory)
	divider.BackgroundTransparency = .6
	local title = Instance.new("TextLabel")
	title.Name = "Health"
	title.BackgroundTransparency = 1
	title.Position = UDim2.fromOffset(28,0)
	title.Size = UDim2.fromOffset(81,16)
	title.TextScaled=true
	Instance.new('UITextSizeConstraint',title).MaxTextSize=12
	title.TextColor3,title.Font,title.TextSize = ivory,Enum.Font.GothamBold,12
	title.Parent = panel
	local track = box(panel,"Track",UDim2.fromOffset(5,16),UDim2.fromOffset(102,6),Color3.fromRGB(65,56,60))
	local loss = box(track,"Hit",UDim2.new(),UDim2.fromScale(1,1),Color3.fromRGB(255,185,86))
	local fill = box(track,"Fill",UDim2.new(),UDim2.fromScale(1,1),colors[1])
	fill.ZIndex = 2
	gui.Parent = part
	return {gui=gui,title=title,badge=badge,fill=fill,loss=loss,edge=edge,serial=0}
end

local function read(m,deposit)
	local maximum = deposit and m:GetAttribute("OreMaxHP") or m:GetAttribute("Hits")
	if type(maximum) ~= "number" or not (maximum >= 1 and maximum < math.huge) then return end
	local hp
	if deposit then
		hp = m:GetAttribute("OreHP")
	else
		maximum = math.floor(maximum)
		hp = maximum - (tonumber(m:GetAttribute("MineStr")) or 0)
	end
	if type(hp) ~= "number" or hp ~= hp then return end
	if m:GetAttribute("Spent") then hp = 0 end
	return math.clamp(hp,0,maximum),maximum
end

local function draw(b,m,deposit)
	local hp,max = read(m,deposit)
	if not hp then return end
	local fraction = hp/max
	local grade = math.clamp(tonumber(m:GetAttribute("GradeNumber") or m:GetAttribute("Quality") or m:GetAttribute("Grade")) or 1,1,5)
	local tint = colors[grade] or colors[1]
	b.badge.Text,b.badge.TextColor3 = roman[grade] or "I",tint
	-- 2026-12-19: show the player's level in the ore bar title when it fits (Lv3 84/120).
	local lv = 0
	local okP, localPlayer = pcall(function() return Players.LocalPlayer end)
	if okP and localPlayer then
		local rawLv = tonumber(localPlayer:GetAttribute("W_Level"))
		if rawLv and rawLv == rawLv and rawLv >= 1 then lv = math.floor(rawLv) end
	end
	if lv > 0 then
		b.title.Text = string.format("Lv%d %d/%d HP",lv,math.ceil(hp-.000001),math.ceil(max-.000001))
	else
		b.title.Text = string.format("%d / %d HP",math.ceil(hp-.000001),math.ceil(max-.000001))
	end
	if b.previous == fraction and b.grade == grade and b.level == lv then return end
	local damage = b.previous ~= nil and fraction < b.previous
	b.previous,b.grade,b.level = fraction,grade,lv
	b.serial += 1
	local token = b.serial
	local size = UDim2.fromScale(fraction,1)
	local color = fraction <= .25 and colors[5] or fraction <= .5 and colors[4] or tint
	if b.front then b.front:Cancel() b.back:Cancel() b.flash:Cancel() end
	if not damage then
		b.gui.Enabled = hp > 0
		b.fill.Size,b.loss.Size = size,size
		b.fill.BackgroundColor3,b.edge.Color = color,tint
		return
	end
	b.gui.Enabled = true
	b.fill.BackgroundColor3,b.edge.Color = ivory,ivory
	b.front = TweenService:Create(b.fill,TweenInfo.new(.13,Enum.EasingStyle.Quad,Enum.EasingDirection.Out),{Size=size,BackgroundColor3=color})
	b.back = TweenService:Create(b.loss,TweenInfo.new(.19,Enum.EasingStyle.Sine,Enum.EasingDirection.Out,0,false,.13),{Size=size})
	b.flash = TweenService:Create(b.edge,TweenInfo.new(.26),{Color=tint})
	b.front:Play() b.back:Play() b.flash:Play()
	if hp == 0 then
		task.delay(.55,function()
			if b.serial == token and b.gui.Parent then b.gui.Enabled = false end
		end)
	end
end

local watching = {}
local refreshers = {}
local function bind(m,deposit)
	if not m:IsA("Model") or watching[m] then return end
	local links, bar, pending, alive = {},nil,false,true
	local function refresh()
		pending = false
		if not alive or not m.Parent then return end
		-- Streaming can remove all parts and keep their Model. Discard the
		-- previous anchor even when no replacement has streamed back yet.
		local part = m:FindFirstChild(deposit and "Trigger" or "Core") or m:FindFirstChild("Body") or m.PrimaryPart
		if not part or not part:IsA("BasePart") or not part:IsDescendantOf(m) then
			part = m:FindFirstChildWhichIsA("BasePart",true)
		end
		if bar and (not part or bar.gui.Parent ~= part or not bar.gui:IsDescendantOf(m)) then
			bar.gui:Destroy()
			bar = nil
		end
		if not part then return end
		if not bar then
			if not read(m,deposit) then return end
			bar = meter(m,part)
		end
		-- The grade lives in the bar. Avoid a second tag over the same rock.
		local old = m:FindFirstChild("GradeTag",true)
		if old and old:IsA("BillboardGui") then old.Enabled = false end
		draw(bar,m,deposit)
	end
	local function queue()
		if pending then return end
		pending = true
		task.defer(refresh)
	end
	watching[m] = function()
		alive = false
		refreshers[m] = nil
		for _,link in links do link:Disconnect() end
		if bar then bar.gui:Destroy() end
		watching[m] = nil
	end
	refreshers[m] = refresh
	for _,key in {"MineStr","Hits","Spent","OreHP","OreMaxHP","Quality","GradeNumber","Grade","W_Level","W_EXP"} do
		table.insert(links,m:GetAttributeChangedSignal(key):Connect(queue))
	end
	table.insert(links,m.DescendantAdded:Connect(function(obj)
		if obj.Name == "GradeTag" or obj:IsA("BasePart") then queue() end
	end))
	table.insert(links,m.DescendantRemoving:Connect(function(obj)
		if bar and (obj == bar.gui or obj:IsA("BasePart")) then queue() end
	end))
	queue()
end

-- The level lives on the local player, so refresh every ore bar when it changes.
local localPlayer = Players.LocalPlayer
if localPlayer then
	localPlayer:GetAttributeChangedSignal("W_Level"):Connect(function()
		for _, refresh in pairs(refreshers) do refresh() end
	end)
end

local folders = {}
local function observe(f)
	if folders[f] or (f.Name ~= "BETA_Nodes" and f.Name ~= "HG_Ores") then return end
	local function add(m) bind(m,f.Name == "HG_Ores") end
	local function remove(m) if watching[m] then watching[m]() end end
	folders[f] = {f.ChildAdded:Connect(add),f.ChildRemoved:Connect(remove)}
	for _,m in f:GetChildren() do add(m) end
end
workspace.ChildAdded:Connect(observe)
workspace.ChildRemoved:Connect(function(f)
	if not folders[f] then return end
	for _,link in folders[f] do link:Disconnect() end
	folders[f] = nil
	for _,m in f:GetChildren() do if watching[m] then watching[m]() end end
end)
for _,f in workspace:GetChildren() do observe(f) end
