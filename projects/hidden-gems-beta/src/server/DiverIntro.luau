-- BETA only. The starter stone and the quest spin are earned on the server.
-- They never use paid pulls, pity, Robux or wallet deductions.
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Market = game:GetService("MarketplaceService")
local Save = require(script.Parent.Save)
local Roster = require(RS.Shared.Roster)
local Config = require(RS.Shared.Config)
local Intro = {}
local starters = {mica=true, kit=true, tobit=true}
local busy, last = {}, {}
local random = Random.new()

local function owned(p, id)
	return type(id) == "string" and Roster.byId[id] ~= nil and
		((tonumber(p.inventory["copy:"..id]) or 0)>0 or (p.gemkin and p.gemkin[id] ~= nil)) or false
end

local function unlock(p, id, starter)
	local key = "copy:"..id
	if not starter or not owned(p,id) then
		p.inventory[key] = (p.inventory[key] or 0)+1
	end
	p.gemkin = p.gemkin or {}
	p.gemkin[id] = p.gemkin[id] or 0
	p.cards = p.cards or {}
	local cards = p.cards
	cards.met = cards.met or {}
	cards.met[id] = true
	if starter then
		local party = {id}
		for _, prior in ipairs(cards.party or {}) do
			if prior ~= id then table.insert(party, prior) end
		end
		cards.party = party
		p.freeGirl = id
	end
end

local function write(player, p)
	local d = p.firstDescent
	player:SetAttribute("HG_FirstChoice",d.starter)
	player:SetAttribute("HG_WheelPrize",d.prize)
	player:SetAttribute("HG_FirstStep",d.phase)
	player:SetAttribute("HG_Favorite",p.favoriteGemkin)
	player:SetAttribute("HG_DisplayCard",if player:GetAttribute("HG_CardPass") and p.cardVisible and owned(p,p.favoriteGemkin) then p.favoriteGemkin else nil)
end

local function commit(player,p,refresh)
	write(player,p)
	Save.push(player)
	if refresh then require(script.Parent.GirlCards).refresh(player) end
	task.defer(Save.save,player)
end

local function pass(player)
	local id = Config.favoriteDisplayPassId
	local entitled = false
	if id and id > 0 then
		local ok,result = pcall(Market.UserOwnsGamePassAsync,Market,player.UserId,id)
		entitled = ok and result == true
	end
	if player.Parent then
		player:SetAttribute("HG_CardPass",entitled)
		local p = Save.profile(player)
		if p.firstDescent then write(player,p) end
	end
end

function Intro.join(player)
	local p = Save.profile(player)
	if not player.Parent then return end
	if not p.firstDescent then
		local g = p.guide or {}
		local past = p.tutorialDone or p.firstRunDone or (tonumber(g.step) or 1) >= 4 or (p.pick or 1) > 1
		-- Keep existing collections. Do not replay the opening for advanced divers.
		p.firstDescent = {phase=if past then "done" else "ore", starter=if past then p.freeGirl else nil}
		p.cardVisible = false
	end
	write(player,p)
	if p.firstDescent.phase=="ore" then
		task.spawn(function()
			local ch=player.Character or player.CharacterAdded:Wait()
			local root=ch:WaitForChild("HumanoidRootPart",8)
			local rock=workspace:FindFirstChild("BETA_Nodes") and workspace.BETA_Nodes:FindFirstChild("StarterRock")
			if not root or not rock or not rock:FindFirstChild("Body") or (root.Position-rock.Body.Position).Magnitude>30 then return end
			local ore=rock.Body.Position
			local slots={Vector3.new(-2.85,1.72,6.25),Vector3.new(.8,1.72,7.1),Vector3.new(-6.3,1.72,3.2),Vector3.new(3.6,1.72,5.95)}
			local pos=ore+slots[1]
			for _,offset in ipairs(slots) do
				local free=true
				for _,other in ipairs(Players:GetPlayers()) do
					local part=other~=player and other.Character and other.Character:FindFirstChild("HumanoidRootPart")
					if part and (part.Position-(ore+offset)).Magnitude<3.5 then free=false break end
				end
				if free then pos=ore+offset break end
			end
			root.CFrame=CFrame.lookAt(pos,Vector3.new(ore.X,pos.Y,ore.Z))
		end)
	end
	task.spawn(pass,player)
end

function Intro.breakOre(player, model)
	local p = Save.profile(player)
	local d = p.firstDescent
	if not d then return false end
	local nodes=workspace:FindFirstChild("BETA_Nodes")
	local starter = nodes and model == nodes:FindFirstChild("StarterRock")
	if d.phase=="ore" and starter then
		d.phase="choose"
	elseif d.phase=="partner" then
		d.phase="spin"
	else
		return false
	end
	commit(player,p,false)
	return starter
end

-- Use the existing Well rank probabilities, then choose uniformly among
-- current roster entries of that tier. Empty tiers have no tickets.
local function draw()
	local well = require(script.Parent.DeepWell)
	local tiers, total = {}, 0
	for _,g in ipairs(Roster.all) do
		local rank = well.RANKS[Roster.tierRank[g.rarity]]
		if rank and well.RATES[rank] then
			tiers[rank] = tiers[rank] or {}
			table.insert(tiers[rank],g.id)
		end
	end
	for rank in pairs(tiers) do total += well.RATES[rank] end
	if total <= 0 then return end
	local ticket = random:NextNumber()*total
	for _,rank in ipairs(well.RANKS) do
		local pool=tiers[rank]
		if pool then
			ticket -= well.RATES[rank]
			if ticket <= 0 then return pool[random:NextInteger(1,#pool)] end
		end
	end
end

local function request(player,action,id)
	local p = Save.profile(player)
	local d = p.firstDescent
	if not d or player:GetAttribute("HG_SaveState")=="unavailable" then return false,"Rejoin to load your progress." end
	if action=="choose" and d.phase=="choose" and type(id)=="string" and starters[id] and Roster.byId[id] then
		d.starter,d.phase=id,"partner"
		unlock(p,id,true)
		-- Existing early saves may already have received the pickaxe budget.
		local g=p.guide or {}
		local paid=g.awarded or {}
		local part=(g.awardPartial or {})[1] or (g.awardPartial or {})["1"] or {}
		if not (paid[1] or paid["1"]) then
			local wallet=require(script.Parent.Wallet)
			if not part.dust then wallet.add(player,"shards",250,"first partner") end
			if not part.exp and not part.glimmer then wallet.add(player,"exp",20,"first partner") end
		end
		commit(player,p,true)
		return true,id
	elseif action=="spin" and d.phase=="spin" and not d.prize then
		local prize=draw()
		if not prize then return false,"The wheel is resting. Try again." end
		d.phase,d.prize="result",prize
		unlock(p,prize,false)
		commit(player,p,true)
		return true,prize
	elseif action=="continue" and d.phase=="result" then
		d.phase="done"
		commit(player,p,false)
		return true
	elseif action=="hide" then
		p.cardVisible=false
		commit(player,p,false)
		return true
	elseif action=="show" then
		if not player:GetAttribute("HG_CardPass") then return false,"Display pass required." end
		if not owned(p,id) then return false,"Choose an owned Gem-Kin." end
		p.cardVisible,p.favoriteGemkin=true,id
		commit(player,p,false)
		return true
	end
	return false,"That action is unavailable."
end

-- Keep the authored mining target, prompts and health attributes intact.
-- Dress it before MiningService takes its snapshot for break and regrowth.
local function dressRock()
	local nodes=workspace:FindFirstChild("BETA_Nodes")
	local rock=nodes and nodes:FindFirstChild("StarterRock")
	local body=rock and rock:FindFirstChild("Body")
	if not body or rock:GetAttribute("FirstLight") then return end
	local V,F,A,C=Vector3.new,CFrame.new,CFrame.Angles,Color3.fromRGB
	local home=F(body.Position-V(0,2,0))
	local function place(name,sz,pose,color,material)
		local part=rock:FindFirstChild(name) or Instance.new("Part")
		part.Name=name
		part.Anchored=true
		part.Size=sz
		part.CFrame=home*pose
		part.Color=color
		part.Material=material or Enum.Material.Slate
		part.CanCollide=part==body
		part.CanQuery=part==body
		part.CanTouch=false
		part.Parent=rock
	end
	place("Body",V(3.47,2.87,3.20),F(0,1.28,0)*A(.19,.38,-.16),C(60,76,81))
	place("Shard1",V(2.13,1.9,2.48),F(-1.2,.83,.26)*A(.2,-.08,.48),C(75,94,91))
	place("Shard2",V(2.65,1.75,1.9),F(.88,.71,.87)*A(-.23,-.45,-.39),C(67,77,83))
	place("Shard3",V(2.37,1.15,1.51),F(-.6,.5,1.45)*A(-.18,.32,.14),C(84,93,89))
	place("Shard4",V(1.59,1.74,1.93),F(1.36,.72,-.46)*A(.46,.15,-.24),C(84,96,94))
	local mat=Enum.Material.SmoothPlastic
	local function crystal(name,pose,n,shade,tip)
		place(name,V(.86,1.77,.86)*n,pose,shade,mat)
		place(name.." crown",V(.86,.86,.86)*n,pose*F(0,.86*n,0)*A(.76,0,.76),tip,mat)
		place(name.." gleam",V(.084,1.14,.05)*n,pose*F(-.30*n,.20*n,.43*n),tip,mat)
	end
	crystal("Crystal",F(-.38,2.98,.42)*A(.22,.48,.20),1.19,C(33,167,148),C(150,248,212))
	crystal("Ember",F(-1.33,2.1,1)*A(.43,-.21,.81),.87,C(218,108,51),C(255,198,114))
	crystal("Gale",F(.94,2.41,.8)*A(.41,.06,-.69),1,C(80,134,193),C(165,218,255))
	place("Vein",V(.18,1.72,.21),F(-.45,1.55,1.6)*A(-.25,.3,-.63),C(217,168,83),mat)
	place("Vein tip",V(.18,.89,.23),F(-.52,.86,2.02)*A(-.6,.3,.87),C(217,168,83),mat)
	local lamp=rock:FindFirstChildWhichIsA("PointLight",true)
	if lamp then lamp.Enabled=false end
	rock:SetAttribute("FirstLight",true)
end

function Intro.start()
	dressRock()
	local api=Instance.new("RemoteFunction")
	api.Name="FirstDescent"
	api.OnServerInvoke=function(player,action,id)
		if busy[player] or os.clock()-(last[player] or -1)<.14 then return false,"Try again in a moment." end
		last[player],busy[player]=os.clock(),true
		local ok,accepted,answer=pcall(request,player,action,id)
		busy[player]=nil
		if not ok then warn("[FirstDescent]",accepted) return false,"Please try again." end
		return accepted,answer
	end
	api.Parent=RS
	Market.PromptGamePassPurchaseFinished:Connect(function(player,id,bought)
		if bought and id==Config.favoriteDisplayPassId and id>0 then task.spawn(pass,player) end
	end)
	Players.PlayerRemoving:Connect(function(player) busy[player],last[player]=nil,nil end)
end
return Intro