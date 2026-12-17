local H = require(game.ReplicatedStorage.Shared.HudLayout)
local pg = game.Players.LocalPlayer:WaitForChild("PlayerGui")
local gui = Instance.new("ScreenGui")
gui.Name="HudNotices"
gui.ResetOnSpawn=false
gui.IgnoreGuiInset=true
gui.Parent=pg
gui.DisplayOrder=H.NoticeLayer
local panel,compactQuest,plan
local queue,history={},{}
local active,progress,currentMessage,docked
local running=false
local frame=game:GetService("RunService").RenderStepped
local font=Enum.Font.BuilderSansBold

local function makeLine()
	local line=Instance.new("TextLabel")
	line.Name="Notice"
	line.BackgroundColor3=Color3.fromRGB(26,22,26)
	line.TextColor3=Color3.fromRGB(255,222,158)
	line.Font=font
	line.TextSize=H.NoticeFont
	line.TextXAlignment=Enum.TextXAlignment.Center
	line.Visible=false
	Instance.new("UICorner",line).CornerRadius=UDim.new(0,H.Radius)
	Instance.new("UIScale",line)
	line.Parent=gui
	return line
end

local function draw()
	if not active then return end
	local r,scale=H.noticeFrame(plan,progress,docked)
	active.Position=UDim2.fromOffset(r.x,r.y)
	active.Size=UDim2.fromOffset(r.w/scale,r.h/scale)
	active.UIScale.Scale=scale
	active.BackgroundTransparency=progress
	active.Visible=not pg:GetAttribute("EdgeMenu")
end
local function summary(message)
	local width=math.min(plan.notice.w-2*H.NoticeInset,plan.quest.w-2*H.QuestInset)
	return H.noticeText(message,width,H.NoticeFont)
end

local function route()
	if not active then return end
	docked=plan.shared and pg:GetAttribute("MineShown")==true
	if docked then compactQuest() end
	for _,entry in history do entry.line.Visible=not docked end
	active.Text=summary(currentMessage)
	draw()
end
local function historyText(message)
	return H.noticeText(message,plan.quest.w-2*H.QuestInset,H.Font)
end
H.bind(gui,function(p)
	plan=p
	for _,entry in history do entry.line.Text=historyText(entry.message) end
	route()
end)
pg:GetAttributeChangedSignal("MineShown"):Connect(route)

local function advance(duration,animate)
	local elapsed=0
	while elapsed<duration do
		local dt=frame:Wait()
		if not pg:GetAttribute("EdgeMenu") then
			elapsed=math.min(duration,elapsed+dt)
			if animate then progress=elapsed/duration end
			draw()
		end
	end
end

local function reserveRow()
	compactQuest()
	if #history==H.NoticeRows then
		table.remove(history,1).line:Destroy()
	end
	for i,entry in history do
		entry.line.Position=UDim2.fromOffset(H.QuestInset,H.QuestTitle+(#history-i+1)*H.NoticeRowHeight)
		entry.line.Visible=true
	end
end

local function drain()
	while #queue>0 do
		while not panel or plan.notice.w<H.NoticeMin or pg:GetAttribute("EdgeMenu") do frame:Wait() end
		local message=table.remove(queue,1)

		currentMessage=message
		active=makeLine()
		progress=0
		route()
		advance(H.NoticeSeconds,false)
		reserveRow()
		if docked then
			for _,entry in history do entry.line.Visible=false end
		end
		advance(H.NoticeShrink,true)
		for _,entry in history do entry.line.Visible=true end
		-- Reparent the very same label at the same centre and effective font.
		active.UIScale:Destroy()
		active.TextSize=H.Font
		-- Keep whole hints when they fit, but use the same short crest name in both states.
		active.Text=historyText(currentMessage)
		active.Position=UDim2.fromOffset(H.QuestInset,H.QuestTitle)
		active.Size=UDim2.new(1,-2*H.QuestInset,0,H.NoticeRowHeight)
		active.Parent=panel
		table.insert(history,{line=active,message=message})
		active=nil
	end
	running=false
end

local function push(message)
	if type(message)~="string" or not message:find("%S") then return end

	table.insert(queue,message)
	if not running then running=true task.defer(drain) end
end

local function attach(card,compact)
	panel,compactQuest=card,compact
end

local function recent()
	local messages={}
	for _,entry in history do table.insert(messages,entry.message) end
	return messages
end

-- A menu replaces the edge controls. Restore only the surfaces we hid.
local owned={TopBar=true,PickaxeChip=true,BottomRow=true,Tags=true,QuestPanel=true,GuideButton=true,HealthBar=true,HG_UltBar=true,Bar=true,Notice=true}
local hidden={}
local function sync()
	local menu=pg:GetAttribute("EdgeMenu")
	if not menu then
		for v in hidden do if v.Parent then v.Visible=true end end
		table.clear(hidden)
		return
	end
	for _,name in {"SnipeHud","GuideHud","MineLifeHud","HG_Ultimate","HG_Hud","HudNotices"} do
		local layer=pg:FindFirstChild(name)
		if layer then
			for _,v in layer:GetChildren() do
				if owned[v.Name] and v.Visible then
					if v~=active then hidden[v]=true end
					v.Visible=false
				end
			end
		end
	end
end
pg:GetAttributeChangedSignal("EdgeMenu"):Connect(sync)
local crests={}
local function track(v)
	if v.Name=="Find label" and v:IsA("BillboardGui") and v.Parent:IsA("BasePart") then
		v.Enabled=false
		crests[v]=false
	end
end
workspace.DescendantAdded:Connect(track)
task.defer(function()
	for _,part in workspace:GetChildren() do
		if part.Name:match("^Crest ") then
			for _,v in part:GetChildren() do track(v) end
		end
	end
	while gui.Parent do
		local ch=game.Players.LocalPlayer.Character
		for v,wasNear in crests do
			if not v.Parent then crests[v]=nil
			elseif ch then
				local near=(ch:GetPivot().Position-v.Parent.Position).Magnitude<=H.CrestRange
				local label=v:FindFirstChildOfClass("TextLabel")
				if near and not wasNear and label then push(label.Text) end
				crests[v]=near
			end
		end
		task.wait(H.ScanInterval)
	end
end)
return {push=push,attach=attach,history=recent}