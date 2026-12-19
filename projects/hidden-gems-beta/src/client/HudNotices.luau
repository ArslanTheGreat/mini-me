local H = require(game.ReplicatedStorage.Shared.HudLayout)
local pg = game.Players.LocalPlayer:WaitForChild("PlayerGui")
local gui = Instance.new("ScreenGui")
gui.Name="HudNotices"
gui.ResetOnSpawn=false
gui.IgnoreGuiInset=false
gui.Parent=pg
gui.DisplayOrder=H.NoticeLayer
local queue,history={},{}
local running=false
local line=Instance.new("TextLabel")
line.Name="Notice"
line.BackgroundColor3=Color3.fromRGB(23,31,36)
line.BackgroundTransparency=.04
line.TextColor3=Color3.fromRGB(255,228,171)
line.Font=Enum.Font.BuilderSansBold
line.TextSize=14
line.TextWrapped=true
line.TextTruncate=Enum.TextTruncate.AtEnd
line.Visible=false
line.Parent=gui
Instance.new("UICorner",line).CornerRadius=UDim.new(0,10)
local border=Instance.new("UIStroke")
border.ApplyStrokeMode=Enum.ApplyStrokeMode.Border
border.Color=Color3.fromRGB(158,133,86)
border.Parent=line
local function layout()
	local w=gui.AbsoluteSize.X
	local space=w-378
	if gui.AbsoluteSize.Y>w and w<573 then
		local wid=math.min(190,math.floor(w*.46))
		line.Position=UDim2.fromOffset(w-wid-10,95)
		line.Size=UDim2.fromOffset(wid,54)
	elseif space>=195 then
		local wid=math.min(330,space)
		line.Position=UDim2.fromOffset(130+math.floor((space-wid)*.5),8)
		line.Size=UDim2.fromOffset(wid,42)
	else
		line.Position=UDim2.fromOffset(10,98)
		line.Size=UDim2.fromOffset(math.min(188,w*.44),50)
	end
end
gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(layout)
layout()
local function drain()
	while #queue>0 do
		local msg=table.remove(queue,1)
		line.Text=msg
		local elapsed=0
		while elapsed<2.3 do
			local menu=pg:GetAttribute("EdgeMenu")
			line.Visible=not menu or menu==""
			if line.Visible then elapsed+=task.wait(.05) else task.wait(.1) end
		end
		line.Visible=false
	end
	running=false
end
local function push(message)
	if type(message)~="string" or not message:find("%S") then return end
	if queue[#queue]==message or (line.Visible and line.Text==message) then return end
	table.insert(history,1,message)
	if #history>8 then table.remove(history) end
	if #queue==4 then table.remove(queue,1) end
	table.insert(queue,message)
	if not running then running=true task.defer(drain) end
end
local function attach() end
local function recent() return table.clone(history) end
local owned={TopBar=true,PickaxeChip=true,BottomRow=true,Tags=true,QuestPanel=true,GuideButton=true,HealthBar=true,HG_UltBar=true,Bar=true,Notice=true}
local hidden={}
local function sync()
	local menu=pg:GetAttribute("EdgeMenu")
	if not menu or menu=="" then
		for v in hidden do if v.Parent then v.Visible=true end end
		table.clear(hidden)
		return
	end
	for _,name in {"SnipeHud","GuideHud","MineLifeHud","HG_Ultimate","HG_Hud","HudNotices"} do
		local layer=pg:FindFirstChild(name)
		if layer then
			for _,v in layer:GetChildren() do
				if owned[v.Name] and v.Visible then
					if v~=line then hidden[v]=true end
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
