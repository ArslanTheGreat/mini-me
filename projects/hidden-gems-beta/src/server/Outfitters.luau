local Players=game:GetService("Players")
local Beta=script.Parent.BetaServer
local Save=require(Beta.Save)
local Wallet=require(Beta.Wallet)
local Inventory=require(Beta.Inventory)
local Growth=require(script.Parent.GemGrowth)
local Ride=require(Beta.Ride)
local ToolOwn=require(Beta.ToolOwn)
local Config=require(game.ReplicatedStorage.Shared.Config)
local PickaxeLadder=require(game.ReplicatedStorage.Shared.PickaxeLadder)
local C=Config.outfitters
local Market={}
local ropes,locks={},{}
local catalog={}
for _,item in C.items do catalog[item.id]=item end

local function part(parent,name,size,cf,color)
	local v=Instance.new("Part")
	v.Name=name
	v.Anchored=true
	v.CanCollide=false
	v.CanTouch=false
	v.CanQuery=false
	v.Size=size
	v.CFrame=cf
	v.Color=color
	v.Material=Enum.Material.Wood
	v.Parent=parent
	return v
end

local function removeRope(player)
	if ropes[player] then ropes[player]:Destroy() ropes[player]=nil end
end
Players.PlayerRemoving:Connect(function(player)
	removeRope(player)
	locks[player]=nil
end)

local function ground(ch,pos)
	local params=RaycastParams.new()
	params.FilterType=Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances={ch}
	params.RespectCanCollide=true
	local hit=workspace:Raycast(pos,-Vector3.yAxis*C.groundDepth,params)
	if hit and hit.Normal.Y>=C.floorSlope and hit.Instance.Anchored then return hit.Position end
end
local function clear(ch,center,size)
	local filter=OverlapParams.new()
	filter.FilterType=Enum.RaycastFilterType.Exclude
	filter.FilterDescendantsInstances={ch}
	filter.RespectCanCollide=true
	return #workspace:GetPartBoundsInBox(CFrame.new(center),size,filter)==0
end

local function rope(player,root)
	if ropes[player] then removeRope(player) return "Rope packed" end
	local base=ground(player.Character,root.Position+root.CFrame.LookVector*C.ropeRange)
	if not base then return "Face a clear patch of ground" end
	local center=base+Vector3.yAxis*C.ropeHeight/2
	local size=Vector3.new(C.ladderWidth,C.ropeHeight,C.ladderWidth)
	if not clear(player.Character,center+Vector3.yAxis*C.ropeWidth,size) then return "Needs clear space above" end
	local truss=Instance.new("TrussPart")
	truss.Name="Rope ladder"
	truss.Anchored=true
	truss.Transparency=1
	truss.Size=size
	truss.Position=center
	truss.Parent=workspace
	ropes[player]=truss
	local w=C.ropeWidth
	for _,x in {-1,1} do
		part(truss,"Rope",Vector3.new(w,C.ropeHeight,w),CFrame.new(center+Vector3.xAxis*x*C.ladderWidth/2),C.brass)
	end
	for y=C.rungGap,C.ropeHeight,C.rungGap do
		part(truss,"Rung",Vector3.new(size.X,w,w),CFrame.new(base+Vector3.yAxis*y),C.wood)
	end
	task.delay(C.ropeLife,function() if ropes[player]==truss then removeRope(player) end end)
	return "Rope set"
end

local function anchor(player,p,root,back)
	local ch=player.Character
	if not back then
		local at=ground(ch,root.Position)
		if not at or not clear(ch,at+Vector3.yAxis*C.landing,C.clearance) then return "Stand on clear ground" end
		p.anchor={place=game.PlaceId,x=at.X,y=at.Y,z=at.Z}
		return "Return spot saved"
	end
	local a=p.anchor
	if not a or a.place~=game.PlaceId then return "Set a spot here first" end
	local target=Vector3.new(a.x,a.y+C.landing,a.z)
	local hit=ground(ch,target)
	if not hit or math.abs(hit.Y-a.y)>C.rungGap or not clear(ch,target,C.clearance) then return "Spot is blocked" end
	ch:PivotTo(CFrame.new(target))
	root.AssemblyLinearVelocity=Vector3.zero
	return "Returned to your spot"
end

local function attachLight(root)
	if root:FindFirstChild("BeltLight") then return end
	local light=Instance.new("PointLight")
	light.Name="BeltLight"
	light.Color=C.brass
	light.Brightness=C.brightness
	light.Range=C.lightRange
	light.Parent=root
end
local function lantern(player,on)
	local ch=player.Character
	local root=ch and ch:FindFirstChild("HumanoidRootPart")
	if not root then return "Wait for your character" end
	if on then
		attachLight(root)
		player:SetAttribute("HG_LanternOn",true)
		return "Lantern on, and it stays on"
	end
	local light=root:FindFirstChild("BeltLight")
	if light then light:Destroy() end
	player:SetAttribute("HG_LanternOn",false)
	return "Lantern off"
end
-- pass 170: the Miner's Chalk. The Tool itself belongs to ToolOwn; this only puts it in the hand or away.
local function chalkUse(player)
	local ch=player.Character
	local hum=ch and ch:FindFirstChildOfClass("Humanoid")
	if not hum then return "Wait for your character" end
	local held=ch:FindFirstChild("HG_Tool_chalk")
	if held and held:IsA("Tool") then
		hum:UnequipTools()
		return "Chalk in the bag"
	end
	local ok,line=pcall(ToolOwn.equip,player,"chalk")
	if ok and type(line)=="string" and string.find(line,"in hand",1,true) then return "Chalk in hand" end
	return "Chalk stays in the bag"
end

-- pass 169: a light the player switched on comes back with the next character
Players.PlayerAdded:Connect(function(player)
	task.spawn(function()
		task.wait(3)
		local ok,p=pcall(Save.profile,player)
		if ok and p and (p.inventory.chalk or 0)>0 then player:SetAttribute("HG_Chalk",true) end
	end)
	player.CharacterAdded:Connect(function(ch)
		if not player:GetAttribute("HG_LanternOn") then return end
		task.wait(0.6)
		local root=ch:FindFirstChild("HumanoidRootPart")
		if root then attachLight(root) end
	end)
end)

local function use(player,p,root,id,action)
	-- pass 169/171: skates, the bike, the reli-bike and the hoverboard are real rides, owned and driven by Ride
	if id=="skates" or id=="bike" or id=="reli_bike" or id=="hoverboard" then
		local ok,why=Ride.toggle(player,id)
		if not ok then return why end
		return catalog[id].name..(if why=="off" then " put away" else " ready")
	end
	if id=="anchor" then return anchor(player,p,root,action=="return") end
	if id=="rope" then return rope(player,root) end
	if id=="chalk" then return chalkUse(player) end
	if id=="belt_lantern" then
		return lantern(player,not player:GetAttribute("HG_LanternOn"))
	end
	local old=root:FindFirstChild("RideLook")
	if old then
		local same=old:GetAttribute("Gear")==id
		old:Destroy()
		if same then return "Look removed" end
	end
	local badge=part(root,"RideLook",C.markerSize,root.CFrame*C.markerOffset,if id=="bike" then C.wood elseif id=="skates" then C.teal else C.brass)
	badge:SetAttribute("Gear",id)
	local face=Instance.new("SurfaceGui")
	face.Face=Enum.NormalId.Back
	face.MaxDistance=C.signRange
	face.Parent=badge
	local mark=Instance.new("TextLabel")
	mark.Size=UDim2.fromScale(1,1)
	mark.BackgroundTransparency=1
	mark.TextScaled=true
	mark.Font=Enum.Font.BuilderSansBold
	mark.TextColor3=if id=="reli_bike" then C.wood else C.ui.ink
	mark.Text=string.upper(catalog[id].name)
	mark.Parent=face
	badge.Massless=true
	local weld=Instance.new("WeldConstraint")
	weld.Part0=root
	weld.Part1=badge
	weld.Parent=badge
	badge.Anchored=false
	return catalog[id].name.." look equipped"
end

local function pickRow(p)
	local pick=math.clamp(math.floor(tonumber(p.pick) or 1),1,PickaxeLadder.MAX_TIER)
	local nextPick=pick+1
	if nextPick>PickaxeLadder.MAX_TIER then
		return nil,pick
	end
	return PickaxeLadder.row(nextPick),pick
end

function Market.state(player)
	local p=Save.profile(player)
	local data=Growth.bag(p)
	data.items={}
	local row,pick=pickRow(p)
	for _,item in ipairs(C.items) do
		if item.id=="pick_up" then
			if row then
				table.insert(data.items,{id="pick_up",name=row.name,short="PICK",price=row.price,exp=row.exp,
					note=string.format("Needs %d EXP. Blade changes in hand.",row.exp),use="Equip"})
			else
				table.insert(data.items,{id="pick_up",name="Top pickaxe tier",short="PICK",price=0,exp=0,
					note="Top tier reached",use="Equip"})
			end
		else
			table.insert(data.items,item)
		end
	end
	data.owned={}
	for _,item in ipairs(data.items) do
		if item.id~="pick_up" then data.owned[item.id]=(p.inventory[item.id] or 0)>0 end
	end
	data.spot=p.anchor and p.anchor.place==game.PlaceId or false
	data.pick=pick
	data.pickAfter=pick
	player:SetAttribute("HG_Chalk",(p.inventory.chalk or 0)>0)
	return data
end
function Market.request(player,id,action)
	action=action or "buy"
	local item=catalog[id]
	if not item or game.PlaceId~=Config.Warp.Places.Wellmouth then return end
	local now=os.clock()
	if (locks[player] or 0)>now then return end
	locks[player]=now+C.requestGap
	local state=player:GetAttribute("HG_SaveState")
	if state~="ready" and state~="test" then return {line="Save unavailable"} end
	local p=Save.profile(player)
	local ch=player.Character
	local root=ch and ch:FindFirstChild("HumanoidRootPart")
	local hum=ch and ch:FindFirstChildOfClass("Humanoid")
	if not root or not hum or hum.Health<=0 then return {line="Wait for your character"} end
	local owned=(p.inventory[id] or 0)>0
	local message
	if action=="buy" and id=="pick_up" then
		local row,pick=pickRow(p)
		if not row then return {line="Top pickaxe tier reached"} end
		local price=row.price or 0
		local exp=row.exp or 0
		local shortShards=price>0 and Wallet.balance(player,"shards")<price
		local shortExp=exp>0 and Wallet.balance(player,"exp")<exp
		if shortShards and shortExp then return {line="Not enough Shards and EXP"} end
		if shortShards then return {line="Not enough Shards"} end
		if shortExp then return {line="Not enough EXP"} end
		if price>0 and not Wallet.spend(player,"shards",price,"shop "..row.name) then return {line="Not enough Shards"} end
		if exp>0 and not Wallet.spend(player,"exp",exp,"shop "..row.name) then
			if price>0 then Wallet.add(player,"shards",price,"refund "..row.name) end
			return {line="Not enough EXP"}
		end
		p.pick=pick+1
		Save.push(player)
		local okSync,syncLine=pcall(ToolOwn.sync,player)
		if not okSync then print("[Shop] ToolOwn.sync failed: "..tostring(syncLine)) end
		local okEquip,equipLine=pcall(ToolOwn.equip,player,"pickaxe")
		if not okEquip then print("[Shop] ToolOwn.equip failed: "..tostring(equipLine)) end
		message="bought "..row.name
		print(string.format("[Shop] %s bought %s for %d shards + %d exp, pick %d",player.Name,row.name,price,exp,pick+1))
	elseif action=="buy" then
		if owned then return {line="Already owned"} end
		if (root.Position-C.position).Magnitude>C.reach then return {line="Stand at the Outfitters counter in the market"} end
		-- 2026-12-19: prices are Shards plus a little EXP; name the currency that is short.
		local exp=item.exp or 0
		local shortShards=item.price>0 and Wallet.balance(player,"shards")<item.price
		local shortExp=exp>0 and Wallet.balance(player,"exp")<exp
		if shortShards and shortExp then return {line="Not enough Shards and EXP"} end
		if shortShards then return {line="Not enough Shards"} end
		if shortExp then return {line="Not enough EXP"} end
		if item.price>0 and not Wallet.spend(player,"shards",item.price,"Wellmouth "..id) then return {line="Not enough Shards"} end
		if exp>0 and not Wallet.spend(player,"exp",exp,"Wellmouth "..id) then
			if item.price>0 then Wallet.add(player,"shards",item.price,"refund "..id) end
			return {line="Not enough EXP"}
		end
		p.inventory[id]=1
		if Inventory.def(id) and Inventory.def(id).slot=="pick" then Inventory.equip(player,id) end
		if id=="chalk" then player:SetAttribute("HG_Chalk",true) end
		message=item.name.." purchased"
		if id=="belt_lantern" then lantern(player,true) end
		Inventory.push(player)
	elseif owned and (action=="use" or (id=="anchor" and action=="return")) then
		message=use(player,p,root,id,action)
	else return {line="Not owned"} end
	-- pass 169: the player sees what they paid for: the item in place, and the camera holds on it
	Ride.focus(player,item.name)
	if action=="buy" or id=="anchor" or id=="hoverboard" then task.spawn(Save.save,player) end
	local data=Market.state(player)
	data.line=message
	-- Round 15: refresh the HUD toast on a purchase so an old line (Took Tier 1 core...) is replaced.
	if action=="buy" then
		local okToast,errToast=pcall(Save.toast,player,string.gsub(message,"^bought ","Bought "))
		if not okToast then print("[Shop] toast update failed: "..tostring(errToast)) end
	end
	if action=="buy" and id=="pick_up" then
		data.pickAfter=tonumber(p.pick) or data.pick
	end
	return data
end
function Market.stall()
	if game.PlaceId~=Config.Warp.Places.Wellmouth or workspace:FindFirstChild("Wellmouth Outfitters") then return end
	local model=Instance.new("Model")
	model.Name="Wellmouth Outfitters"
	local base=CFrame.new(C.position)
	local desk=part(model,"Counter",C.counter,base*CFrame.new(0,C.counter.Y/2,0),C.wood)
	part(model,"Brass edge",Vector3.new(C.counter.X,C.ropeWidth,C.counter.Z),base*CFrame.new(0,C.counter.Y,0),C.brass)
	for _,side in {-1,1} do
		part(model,"Post",C.post,base*CFrame.new(side*(C.counter.X-C.post.X)/2,C.post.Y/2,0),C.wood)
	end
	local w=C.roof.X/C.stripeCount
	for i=1,C.stripeCount do
		part(model,"Canvas",Vector3.new(w,C.roof.Y,C.roof.Z),base*CFrame.new((i-(C.stripeCount+1)/2)*w,C.post.Y,0),if i%2==0 then C.teal else C.brass)
	end
	local sign=part(model,"Outfitters",C.plaque,base*CFrame.new(0,C.signHeight,0),C.teal)
	for _,side in {Enum.NormalId.Front,Enum.NormalId.Back} do
		local face=Instance.new("SurfaceGui")
		face.Face=side
		face.MaxDistance=C.signRange
		face.Parent=sign
		local label=Instance.new("TextLabel")
		label.BackgroundTransparency=1
		label.TextColor3=C.ui.ink
		label.Text="WELLMOUTH  •  OUTFITTERS"
		label.Font=Enum.Font.BuilderSansBold
		label.TextScaled=true
		label.Size=UDim2.fromScale(1,1)
		label.Parent=face
	end
	local prompt=Instance.new("ProximityPrompt")
	prompt.Name="Outfitters"
	prompt.MaxActivationDistance=C.reach-C.landing
	prompt.RequiresLineOfSight=false
	prompt.ActionText="Shop"
	prompt.ObjectText="Wellmouth Outfitters"
	prompt.Parent=desk
	model.Parent=workspace
end
return Market
