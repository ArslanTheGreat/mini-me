local RS=game.ReplicatedStorage
local TS=game:GetService("TextService")
local player=game.Players.LocalPlayer
local C=require(RS.Shared.Config).outfitters
local U=C.ui
local G=C.grid
local View={}
local H=require(RS.Shared.HudLayout)
local pg=player:WaitForChild("PlayerGui")
local equipment,party={},{}
local equip,swap,reveal,revealName,lastData
local header
local mode,revision,busy="Bag",0,false
local tabId=(C.tabs[1] or {}).id or "tools"
local function attrNumber(keys,fallback)
	for _,key in ipairs(keys) do
		local value=tonumber(player:GetAttribute(key))
		if value then return value end
	end
	return fallback
end
-- The bag reads the same live wallet attributes as the HUD, so the first frame and every
-- reward show the same Shards and Glimmer in both places.
local function liveShards()
	return attrNumber({"W_Shards","BETA_Shards","Shards"},tonumber(lastData and lastData.shards) or 0)
end
local function liveGlimmer()
	return attrNumber({"W_Glimmer","BETA_Glimmer","Glimmer"},0)
end
local function walletText()
	return tostring(liveShards()).." Shards  •  "..tostring(liveGlimmer()).." Glimmer"
end

local function box(kind,parent,name,color)
	local v=Instance.new(kind)
	v.Name=name
	v.BorderSizePixel=0
	if color then
		v.BackgroundColor3=color
		local round=Instance.new("UICorner")
		round.CornerRadius=UDim.new(0,U.radius)
		round.Parent=v
	else v.BackgroundTransparency=1 end
	v.Parent=parent
	return v
end
local function text(parent,name,value,size,ink,button)
	local v=box(if button then "TextButton" else "TextLabel",parent,name,if button then U.gold else nil)
	v.Font=Enum.Font.BuilderSansBold
	v.TextSize=size
	v.TextColor3=ink
	v.Text=value
	v.TextTruncate=Enum.TextTruncate.AtEnd
	if button then v.Activated:Connect(button) end
	return v
end
local gui=Instance.new("ScreenGui")
gui.Name="FieldBag"
gui.DisplayOrder=U.order
gui.ResetOnSpawn=false
gui.Enabled=false
gui.Parent=player:WaitForChild("PlayerGui")
local panel=box("Frame",gui,"Panel",U.panel)
panel.AnchorPoint=Vector2.new(.5,1)
panel.Position=UDim2.new(.5,0,1,-U.margin)
panel.Size=UDim2.new(1,-2*U.margin,1,-2*U.margin)
local limit=Instance.new("UISizeConstraint")
limit.MaxSize=Vector2.new(U.width,U.height)
limit.Parent=panel
local stroke=Instance.new("UIStroke")
stroke.Color=U.gold
stroke.Parent=panel
header=box("Frame",gui,"BagHeader",U.panel)
local title=text(panel,"Title","Bag",U.title,U.ink)
title.Position=UDim2.fromOffset(U.margin,0)
title.Size=UDim2.new(.5,-U.margin,0,U.top)
title.TextXAlignment=Enum.TextXAlignment.Left
local wallet=text(panel,"Wallet","",U.body,U.mint)
wallet.Position=UDim2.fromScale(.5,0)
wallet.Size=title.Size
wallet.TextXAlignment=Enum.TextXAlignment.Right
local note=text(panel,"Status","",U.small,U.muted)
note.Position=UDim2.fromOffset(U.margin,U.top-U.gap)
note.Size=UDim2.new(1,-2*U.margin,0,U.badge)

-- pass 170, from the shop research: three tabs, each a grid of six cards in two rows of three, so a thumb
-- reaches every card and the six slots keep their place from tab to tab
local tabs=box("Frame",panel,"Tabs")
tabs.Position=UDim2.fromOffset(U.margin,U.top+U.badge)
tabs.Size=UDim2.new(1,-2*U.margin,0,U.row)
tabs.Visible=false
local tabButtons={}
for i,def in ipairs(C.tabs) do
	local b=text(tabs,"Tab_"..def.id,def.name,U.body,U.ink,function()
		tabId=def.id
		View.request()
	end)
	b.BackgroundColor3=U.tile
	b.AutoButtonColor=false
	b.Size=UDim2.new(1/#C.tabs,-U.gap*(#C.tabs-1)/#C.tabs,1,0)
	b.Position=UDim2.new((i-1)/#C.tabs,U.gap*(i-1)/#C.tabs,0,0)
	tabButtons[def.id]=b
end

local list=box("ScrollingFrame",panel,"Contents")
list.Position=UDim2.fromOffset(U.margin,U.top+U.badge)
list.Size=UDim2.new(1,-2*U.margin,1,-U.top-U.badge-U.foot-U.gap)
list.ScrollBarThickness=U.scroll
list.ScrollBarImageColor3=U.gold
list.CanvasSize=UDim2.new()
list.AutomaticCanvasSize=Enum.AutomaticSize.Y
list.ScrollingDirection=Enum.ScrollingDirection.Y
local layout=Instance.new("UIListLayout")
layout.SortOrder=Enum.SortOrder.LayoutOrder
layout.Padding=UDim.new(0,U.gap)
layout.Parent=list

local function close()
	gui.Enabled=false
	if pg:GetAttribute("EdgeMenu")==mode then pg:SetAttribute("EdgeMenu",nil) end
	revision+=1
	_G.HG_bagOpen=false
end
local tab=text(panel,"Switch","Gear",U.body,U.panel,function() View.open(if mode=="Bag" then "Gear" else "Bag") end)
local done=text(panel,"Close","Close",U.body,U.ink,close)
done.BackgroundColor3=U.tile
for i,v in {tab,done} do
	v.Size=UDim2.new(.5,-U.margin-U.gap,0,U.row)
	v.Position=UDim2.new((i-1)/2,if i==1 then U.margin else U.gap,1,-U.foot)
end

local function row(name,label,value,action)
	local line=box("Frame",list,name,U.tile)
	line.LayoutOrder=#list:GetChildren()
	line.Size=UDim2.fromOffset(math.floor((panel.Size.X.Offset-3*H.Edge)/H.InventoryColumns),H.MIN_TOUCH)
	line.BackgroundColor3=U.tile
	local left=text(line,"Name",label,U.body,U.ink)
	left.TextXAlignment=Enum.TextXAlignment.Left
	left.Position=UDim2.fromOffset(H.Edge,0)
	left.Size=UDim2.new(1,-2*H.Edge,.5,0)
	left.TextSize=H.Font
	left.TextScaled=true
	Instance.new("UITextSizeConstraint",left).MaxTextSize=H.Font
	local right=text(line,"Value",value,H.Font,U.mint)
	right.Position=UDim2.new(0,H.Edge,.5,0)
	right.Size=left.Size
	right.TextXAlignment=Enum.TextXAlignment.Left
	if action then
		local tap=box("TextButton",line,"Tap")
		tap.Text=""
		tap.Size=UDim2.fromScale(1,1)
		tap.Activated:Connect(action)
	end
end
local function section(label,values)
	local keys={}
	for key in values do table.insert(keys,key) end
	table.sort(keys)
	if #keys==0 then row(label,label,"None yet") end
	for _,key in keys do row(key,key,label.." × "..values[key]) end
end
local function clear()
	for _,v in list:GetChildren() do if v~=layout then v:Destroy() end end
end

-- pass 170: six slots in two rows of three, so every card sits inside the 320 px frame and a thumb
-- reaches all of them without a scroll
local function place(cell,order)
	local col=(order-1)%G.cols
	local row=math.floor((order-1)/G.cols)
	cell.Size=UDim2.new(1/G.cols,-G.gap*(G.cols-1)/G.cols,0,G.card)
	cell.Position=UDim2.new(col/G.cols,col*G.gap/G.cols,0,row*(G.card+G.gap))
end

-- one card: name, price, and the pill that says what a tap does. When the player is short of Shards the pill
-- is not a button: it only says how many more are needed, so there is nothing to press and nothing to fail
local function card(item,order,data)
	local owned=data.owned[item.id]==true
	local shards=liveShards()
	local short=math.max(0,item.price-shards)+math.max(0,(tonumber(item.glimmer) or 0)-liveGlimmer())
	local cell=box("Frame",list,"Card_"..item.id,U.tile)
	place(cell,order)
	local name=text(cell,"Name",item.name,U.copyFont,U.ink)
	name.Position=UDim2.fromOffset(6,5)
	name.Size=UDim2.new(1,-12,0,28)
	name.TextSize=U.copyFont
	name.TextWrapped=true
	name.TextYAlignment=Enum.TextYAlignment.Top
	name.TextXAlignment=Enum.TextXAlignment.Left
	local glimmer=tonumber(item.glimmer) or 0
	local cost=if owned then "Owned" elseif glimmer>0 then tostring(item.price).." Shards + "..tostring(glimmer).." Glimmer" else tostring(item.price).." Shards"
	local price=text(cell,"Price",cost,U.copyFont,if owned then U.mint else U.gold)
	price.Position=UDim2.fromOffset(6,if not owned and glimmer>0 then 31 else 35)
	price.Size=UDim2.new(1,-12,0,if not owned and glimmer>0 then 24 else 13)
	price.TextSize=U.copyFont
	price.TextScaled=false
	price.TextWrapped=false
	price.TextTruncate=Enum.TextTruncate.None
	price.TextXAlignment=Enum.TextXAlignment.Left
	if not owned and glimmer>0 then
		-- Round 15: a two-currency price must stay on one line. TextScaled turns wrapping back on,
		-- so pick a fixed size that fits the live card width and keep TextWrapped false.
		price.Font=Enum.Font.BuilderSans
		price.Position=UDim2.fromOffset(2,31)
		price.Size=UDim2.new(1,-4,0,24)
		local font=price.Font
		local function fitPrice()
			local w=price.AbsoluteSize.X
			if w<=0 then return end
			local size=U.copyFont
			while size>6 and TS:GetTextSize(cost,size,font,Vector2.new(10000,10000)).X>w do
				size-=1
			end
			price.TextSize=size
		end
		fitPrice()
		price:GetPropertyChangedSignal("AbsoluteSize"):Connect(fitPrice)
	end
	if owned then
		local back=item.id=="anchor" and data.spot==true
		local pill=box("TextButton",cell,"Go",U.gold)
		pill.Position=UDim2.fromOffset(U.gap,H.PillY)
		pill.Size=UDim2.new(1,-2*U.gap,0,H.MIN_TOUCH)
		pill.Font=Enum.Font.BuilderSansBold
		pill.TextSize=U.copyFont
		pill.Text=if item.id=="anchor" then (if back then "RETURN" else "SET") else item.short
		pill.TextColor3=U.panel
		pill.AutoButtonColor=false
		pill.Activated:Connect(function() View.request(item.id,if item.id=="anchor" and back then "return" else "use") end)
	elseif short>0 then
		local pill=box("Frame",cell,"Short",U.panel)
		pill.Position=UDim2.fromOffset(U.gap,H.PillY)
		pill.Size=UDim2.new(1,-2*U.gap,0,H.MIN_TOUCH)
		local label=text(pill,"Label",tostring(math.ceil(short)).." more",U.copyFont,U.muted)
		label.Size=UDim2.fromScale(1,1)
		label.TextSize=U.copyFont
		label.TextXAlignment=Enum.TextXAlignment.Center
	else
		local buy=box("TextButton",cell,"Buy",U.gold)
		buy.Position=UDim2.fromOffset(U.gap,H.PillY)
		buy.Size=UDim2.new(1,-2*U.gap,0,H.MIN_TOUCH)
		buy.Font=Enum.Font.BuilderSansBold
		buy.TextSize=U.copyFont
		buy.Text="BUY"
		buy.TextColor3=U.panel
		buy.AutoButtonColor=false
		buy.Activated:Connect(function() View.request(item.id,"buy") end)
	end
end
local function emptyCard(order)
	local cell=box("Frame",list,"Empty_"..order,U.tile)
	cell.BackgroundTransparency=.6
	place(cell,order)
	local dash=text(cell,"Dash","-",U.body,U.muted)
	dash.Size=UDim2.fromScale(1,1)
	dash.TextXAlignment=Enum.TextXAlignment.Center
dash.TextYAlignment=Enum.TextYAlignment.Center
end

local function fit(p)
	local small=mode=="Bag"
	header.Visible=small
	H.place(header,p.header)
	limit.MaxSize=Vector2.new(U.width,U.height)
	if small then
		limit.MaxSize=Vector2.new(p.bag.w,p.bag.h)
		H.place(panel,p.bag)
	else
		-- Round 13: on a short phone screen (landscape), keep the shop list visible: use the safe
		-- area above the bottom edge instead of reserving H.BagHeight below a full-height panel.
		-- Round 16: a 320 px portrait phone is also compact, so both card rows and the one-line
		-- price show without scrolling behind the footer.
		local compact=p.h<600
		local topPad=if compact then 8 else H.SafeTop+U.margin
		local bottomPad=if compact then U.margin else H.BagHeight
		panel.AnchorPoint=Vector2.new(.5,1)
		panel.Position=UDim2.new(.5,0,1,-bottomPad)
		panel.Size=UDim2.new(1,-2*U.margin,1,-topPad-bottomPad)
	end
	for _,v in {title,wallet,note} do v.Parent=if small then header else panel end
	local h=if small then H.HeadHeight/2 else U.top
	title.Size=UDim2.new(.5,-U.margin,0,h)
	wallet.Size=title.Size
	note.Position=UDim2.fromOffset(U.margin,h)
	note.Size=UDim2.new(1,-2*U.margin,0,if small then h else U.badge)
	title.TextSize=if small then U.body else U.title
	layout.FillDirection=Enum.FillDirection.Horizontal
	list.ScrollingDirection=if small then Enum.ScrollingDirection.X else Enum.ScrollingDirection.Y
	list.AutomaticCanvasSize=if small then Enum.AutomaticSize.X else Enum.AutomaticSize.Y
end
H.bind(gui,fit)
local function render(data)
	lastData=data
	clear()
	wallet.Text=walletText()
	if mode=="Bag" then
		tabs.Visible=false
		layout.Parent=list
		list.Position=UDim2.fromOffset(H.Edge,U.scroll)
		list.Size=UDim2.new(1,-2*H.Edge,0,H.MIN_TOUCH+U.scroll)
		note.Text=data.line or "Inventory   •   Swipe for more"
		for _,item in equipment do
			row(item.id,item.name,if item.equipped then "Equipped" else "Tap to equip",function() equip(item.id) end)
		end
		if reveal then row("Reveal","New card","Tap to reveal",function() close() reveal() end) end
		for index,girl in party do
			if index==1 then row(girl.id,girl.name,"Lead • "..tostring(girl.rarity or ""))
			else row(girl.id,girl.name,"Lead party",function() swap(girl) end) end
		end
		row("Well","Deep Well",tostring(player:GetAttribute("DW_Shards") or 0).." Shards")
		row("Cards","Gemkin","Cards",function() close() if _G.HG_openCards then _G.HG_openCards(true) end end)
		row("Tools","Equipment","Tools",function() close() if _G.HG_openTools then _G.HG_openTools() end end)
		return
	end
	tabs.Visible=true
	for id,b in tabButtons do
		local on=id==tabId
		b.BackgroundColor3=if on then U.gold else U.tile
		b.TextColor3=if on then U.panel else U.ink
	end
	layout.Parent=nil
	list.Position=UDim2.fromOffset(U.margin,U.top+U.badge+U.row+U.gap)
	list.Size=UDim2.new(1,-2*U.margin,1,-U.top-U.badge-U.row-2*U.gap-U.foot)
	note.Text=data.line or "Tap a card  -  the pill says what it does"
	local def=nil
	for _,d in ipairs(C.tabs) do if d.id==tabId then def=d end end
	local order=0
	for _,id in ipairs(def and def.items or {}) do
		for _,item in ipairs(data.items or {}) do
			if item.id==id then
				order+=1
				card(item,order,data)
			end
		end
	end
	local slots=math.max(G.slots or 6,order)
	for i=order+1,slots do emptyCard(i) end
end

local function redraw()
	if gui.Enabled and mode=="Bag" and lastData then render(lastData) end
end
function View.setEquipment(items,action) equipment,equip=items,action redraw() end
function View.setParty(items,action) party,swap=items,action redraw() end
function View.setReveal(name,action) revealName,reveal=name,action redraw() end
function View.request(id,action)
	if busy then return end
	busy=true
	local ticket=revision
	local ok,result=pcall(function()
		local remotes=RS:WaitForChild("ShopRemotes")
		if id then return remotes:WaitForChild("Buy"):InvokeServer(id,action) end
		return remotes:WaitForChild("State"):InvokeServer()
	end)
	busy=false
	if ticket~=revision then
		if gui.Enabled then View.request() end
		return
	end
	if ok and result and result.owned then render(result)
	else note.Text=if ok and result then result.line else "Try again in a moment" end
end
function View.open(nextMode)
	revision+=1
	mode=nextMode
	lastData=nil
	if _G.HG_closePanels then _G.HG_closePanels() end -- one panel at a time: close other panels before claiming the edge
	pg:SetAttribute("EdgeMenu",mode)
	fit(H.plan(H.viewport(gui.AbsoluteSize.X,gui.AbsoluteSize.Y)))
	list.CanvasSize=UDim2.new()
	tabs.Visible=false
	tabId=(C.tabs[1] or {}).id or tabId
	title.Text=if mode=="Bag" then "BAG" else "OUTFITTERS"
	tab.Text=if mode=="Bag" then "Gear" else "Bag"
	note.Text="Reading inventory..."
	wallet.Text=walletText()
	clear()
	list.CanvasPosition=Vector2.zero
	gui.Enabled=true
	_G.HG_bagOpen=true
	View.request()
end
function View.bind(hud)
	local function toggle()
		if gui.Enabled then close() else View.open("Bag") end
	end
	_G.HG_openBag=toggle
	-- one hook so a test, or the owner, can open a tab by name: the same path a tap takes
	_G.HG_shopTab=function(id)
		if not gui.Enabled then View.open("Gear") end
		tabId=id
		View.request()
	end
	local bag=hud:FindFirstChild("BAG",true)
	if bag then bag.Activated:Connect(toggle) end
	game.ProximityPromptService.PromptTriggered:Connect(function(prompt,who)
		if who==player and prompt.Name=="Outfitters" then View.open("Gear") end
	end)
	local function refreshWallet()
		if not gui.Enabled then return end
		wallet.Text=walletText()
		if mode=="Gear" and lastData then render(lastData) end
	end
	player:GetAttributeChangedSignal("W_Shards"):Connect(refreshWallet)
	player:GetAttributeChangedSignal("W_Glimmer"):Connect(refreshWallet)
end
return View