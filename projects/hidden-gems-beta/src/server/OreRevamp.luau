local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local Shared = RS.Shared
local Config = require(Shared.Config)
local E = Config.economy
local Roster = require(Shared.Roster)
local Beta = script.Parent.BetaServer
local Save = require(Beta.Save)
local Wallet = require(Beta.Wallet)
local Art = require(script.Parent.OreArt)
local Growth = require(script.Parent.GemGrowth)
local Break = require(script.Parent.OreBreak)
local Pools = require(Shared.GemkinPools)
local GemkinMine = require(script.Parent.GemkinMine)
local Ore = {}
local states, index, sessions = {}, {}, {}
local function near(player, t)
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	return root and hum and hum.Health > 0 and (root.Position-t.Position).Magnitude <= E.oreReach
end
local function ready(player)
	local status = player:GetAttribute("HG_SaveState")
	return player.Parent == Players and (status == "ready" or status == "retry" or status == "test")
end
local function stage(s, value)
	s.t:SetAttribute("DamageStage",value)
	s.m:SetAttribute("DamageStage",value)
end
-- Publish the whole deposit, including unopened seams. The HUD reads these
-- values on join, on a streamed-in model and after every accepted hit.
local function setBar(s, fraction)
	local total = math.max(1, E.qualitySeams[s.q] or 1)
	local pool = s.seamHealth * total
	local remaining = math.max(0, total - s.seams - 1) + math.clamp(fraction, 0, 1)
	if s.seams >= total then remaining = 0 end
	s.m:SetAttribute("OreMaxHP", pool)
	s.m:SetAttribute("OreHP", math.clamp(remaining * s.seamHealth, 0, pool))
end

-- 2026-12-19: distance bands from Wellmouth spawn. Far ores are heavier and need more swings.
local function bandOf(pos)
	local bands = E.oreDistanceBands
	if type(bands) ~= "table" or #bands < 1 then
		return { healthMult = 1, hitsMult = 1, index = 1 }
	end
	local spawn = E.oreSpawn
	local ox = if type(spawn) == "table" and type(spawn.x) == "number" then spawn.x else 4000
	local oz = if type(spawn) == "table" and type(spawn.z) == "number" then spawn.z else 812
	local d = 0
	if typeof(pos) == "Vector3" then
		d = math.sqrt((pos.X - ox) * (pos.X - ox) + (pos.Z - oz) * (pos.Z - oz))
	end
	for i, band in ipairs(bands) do
		local maxD = tonumber(band.max) or math.huge
		if d <= maxD then
			return { healthMult = tonumber(band.healthMult) or 1, hitsMult = tonumber(band.hitsMult) or 1, index = i }
		end
	end
	local last = bands[#bands]
	return { healthMult = tonumber(last.healthMult) or 1, hitsMult = tonumber(last.hitsMult) or 1, index = #bands }
end

-- the pool of one seam: the grade's pool, scaled by the ore's distance band, spread over the seams
local function seamHealthOf(q, healthMult)
	local pool = (E.oreHealth and E.oreHealth[q]) or 120
	local seams = math.max(1, E.qualitySeams[q] or 1)
	return (pool * (tonumber(healthMult) or 1)) / seams
end

local function fractionOf(s)
	if not s.seamHealth or s.seamHealth <= 0 then
		return 0
	end
	return math.clamp(s.health / s.seamHealth, 0, 1)
end

local function reset(s)
	s.hits = 0
	s.seamHealth = seamHealthOf(s.q, s.healthMult)
	s.health = s.seamHealth
	s.rolled = {}
	s.paid = 0
	s.copyRolled = false
	stage(s,0)
	setBar(s, 1)
end
local function respawn(s)
	s.seams = 0
	-- 2026-12-19: the next break of this node pays its EXP again
	s.expPaidNode = 0
	reset(s)
	-- PASS 183: a node that comes back starts her at full speed again
	GemkinMine.clearWork(s.m)
	s.m:SetAttribute("Spent",false)
	Break.clear(s.m)
	s.visible(true)
end

-- PASS 186: freeing a core is the short cut time, 2 s, not the old 60 to 180 s hold (coreWork stays the idle
-- number). Any nearby player may free it, not only the one who landed the last hit, so a core never strands.
local function core(s, lander)
	if s.core then return end
	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Free core"
	prompt.ObjectText = Config.gradeNames[s.q]
	prompt.RequiresLineOfSight = false
	prompt.MaxActivationDistance = E.oreReach
	prompt.HoldDuration = Config.coreCutSeconds or 2
	local since, dealt = {}, false
	local function valid(who)
		return who ~= nil and who.Parent == Players and ready(who) and near(who, s.t)
	end
	local function pay(who)
		if dealt or not valid(who) then return end
		dealt = true
		s.core = nil
		prompt:Destroy()
		-- PASS 185: the core pays by grade, next to its chance: 0, 20, 60, 140, 400.
		local reward = (E.corePay and E.corePay[s.q]) or 0
		Growth.cut(Save.profile(who), s.m, s.q)
		if reward > 0 then
			Wallet.add(who, "shards", reward, "ore core")
		end
	end
	prompt.PromptButtonHoldBegan:Connect(function(who)
		if not dealt and valid(who) then since[who] = os.clock() end
	end)
	-- Studio can deliver the release before Triggered, so the timed hold is read once here as well.
	prompt.PromptButtonHoldEnded:Connect(function(who)
		local began = since[who]
		since[who] = nil
		if began and not dealt and valid(who) and (os.clock() - began) >= prompt.HoldDuration - (E.holdGrace or 0.15) then
			pay(who)
		end
	end)
	prompt.Triggered:Connect(pay)
	prompt.Parent = s.t
	s.core = prompt
	-- A player who leaves drops their own hold; the core stays for anyone else standing here.
	local leaving = Players.PlayerRemoving:Connect(function(who)
		since[who] = nil
	end)
	prompt.Destroying:Connect(function()
		leaving:Disconnect()
		s.core = nil
	end)
	task.delay(s.m:GetAttribute("RespawnSeconds"), function()
		if prompt.Parent then prompt:Destroy() end
		if lander and lander.Parent ~= Players then s.core = nil end
	end)
end

local function grant(p,key,n)
	p.inventory[key] = (p.inventory[key] or 0)+n
end

-- 2026-12-19: ten checkpoints, one every 10 per cent of seam health left. Shards and EXP pay in an
-- uneven split across them; the last mark pays the remainder so a seam pays its table total in all.
-- Fragments and the one copy roll still fire at the last mark only.
local function payRoll(s, player, m, index, swing, isLastSeam, totalMarks)
	local q = s.q
	local p = Save.profile(player)
	local rate = E.qualityShardRate[q] or 5
	local lastMark = index >= totalMarks
	local shards
	if lastMark then
		shards = math.max(0, rate - (s.paid or 0))
	else
		local share = (E.oreHealthShares and E.oreHealthShares[index]) or 0
		shards = math.floor(rate * share + 0.5)
	end
	if shards > 0 then
		s.paid = (s.paid or 0) + shards
		Wallet.add(player, "shards", shards, if lastMark then "ore seam" else "ore seam drop")
	end
	-- EXP: the node's table total is spread over its seams and checkpoints.
	local nodeTotal = (E.nodeExp and E.nodeExp[q]) or 0
	local seams = math.max(1, E.qualitySeams[q] or 1)
	local seamExp = nodeTotal / seams
	local expPay = 0
	if isLastSeam and lastMark then
		expPay = math.max(0, nodeTotal - (s.expPaidNode or 0))
	else
		local share = (E.oreExpShares and E.oreExpShares[index]) or 0
		-- Round each checkpoint like the Shard share so a low-grade node does not leave a big lump for the last hit.
		expPay = math.floor(seamExp * share + 0.5)
	end
	if expPay > 0 then
		s.expPaidNode = (s.expPaidNode or 0) + expPay
		Wallet.add(player, "exp", expPay, if lastMark then "ore seam" else "ore seam drop")
	end
	-- PASS 186: one fragment roll a seam, at the last mark, at the table's own chance.
	local chance = (E.fragmentChance and E.fragmentChance[q]) or 0
	if lastMark and chance > 0 and math.random() < chance then
		grant(p, "fragment:" .. tostring(m:GetAttribute("Variant")), (E.fragmentPay and E.fragmentPay[q]) or 1)
	end
	-- PASS 185: one copy roll a node, on the last seam's last mark, so two copies from one node cannot happen
	if isLastSeam and lastMark and not s.copyRolled then
		s.copyRolled = true
		if math.random() < GemkinMine.rareChance((E.copyNodeChance and E.copyNodeChance[q]) or 0.01, swing or {}) then
			local found = Pools.roll(m)
			if found then
				grant(p, "copy:" .. found, 1)
				-- PASS 186: a copy the pack has never met is marked met here, or she can never be set to mine
				p.cards = p.cards or {}
				p.cards.met = p.cards.met or {}
				p.cards.met[found] = true
				-- PASS 302: A COPY FROM A NODE ANNOUNCES ITSELF. The copy went into the bag and nothing told the
				-- player, so a node copy was silent. The Reveal remote is the one the Deep Well already uses: the
				-- client answers with the "New card" chip and prints the girl's id.
				local cardRemotes = RS:FindFirstChild("GirlCardRemotes")
				local revealNow = cardRemotes and cardRemotes:FindFirstChild("Reveal")
				local okCards, Cards = pcall(require, Beta.GirlCards)
				if revealNow and okCards and Cards and Cards.state then
					pcall(function()
						revealNow:FireClient(player, Cards.state(player), found)
					end)
				end
				pcall(Save.push, player)
			end
		end
	end
end
function Ore.hit(player,m)
	local s = states[m]
	if not s or not ready(player) or not near(player,s.t) or m:GetAttribute("Spent") then return false end
	local q = s.q
	local p = Save.profile(player)
	-- PASS 186: a pick gate, with the same line the old seam nodes use. I and II take pick 1, III pick 2,
	-- IV pick 4, V pick 6, so a starter pick cannot mine a grade V node.
	local pickNeed = (E.pickByGrade and E.pickByGrade[q]) or 1
	if (p.pick or 1) < pickNeed then
		Save.toast(player, "This seam needs a " .. (Config.picks[pickNeed] or "better pick") .. ".")
		return false
	end
	-- PASS 184: the seam is a health pool now, not a swing count. One accepted swing takes her damage out of it;
	-- the GemkinMine figure is scaled so the grade's pool is the same work its swings always were, so a strong
	-- girl needs clearly fewer swings and no girl ever needs more than the old count (that count stays a ceiling).
	local girl = GemkinMine.activeId(p)
	local worked = GemkinMine.work(player, m, GemkinMine.swingCycle(p, girl))
	local ctx = {
		floor = Pools.floorOf(m),
		grade = q,
		swing = s.hits + 1,
		cracked = fractionOf(s) < 1,
		first = s.seams == 0 and s.hits == 0,
		worked = worked,
	}
	local swing = GemkinMine.swing(p, girl, ctx)
	local damage = GemkinMine.damage(swing, s.seamHealth, q)
	s.hits += 1
	s.health = math.max(0, s.health - damage)
	-- A roster without mining stats supplies zero damage, but the server
	-- still breaks the seam at qualityHits. Reflect that guaranteed progress
	-- in both presentation layers. Do not change reward marks or swing count.
	local ceiling = math.max(1, math.ceil((E.qualityHits[q] or 3) * (s.hitsMult or 1)))
	local visibleFraction = math.min(fractionOf(s), math.max(0,ceiling-s.hits)/ceiling)
	stage(s,math.min(E.oreStages,math.floor((1-visibleFraction)*E.oreStages+1e-6)))
	setBar(s,visibleFraction)
	-- every mark the health has passed pays once. isLastSeam is the one place a copy can roll.
	local isLastSeam = (s.seams + 1) >= (E.qualitySeams[q] or 1)
	local marks = E.oreHealthMarks or { 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.0 }
	for index, mark in ipairs(marks) do
		if not s.rolled[index] and s.health <= s.seamHealth * mark + 1e-6 then
			s.rolled[index] = true
			payRoll(s, player, m, index, swing, isLastSeam, #marks)
		end
	end
	-- the old swing count is the ceiling: reaching it finishes the seam and pays what is left
	if s.health <= 0 or s.hits >= ceiling then
		-- PASS 186: the ceiling swing spends the rest of the seam, so the bar always finishes at zero
		s.health = 0
		setBar(s, 0)
		for index = 1, #marks do
			if not s.rolled[index] then
				s.rolled[index] = true
				payRoll(s, player, m, index, swing, isLastSeam, #marks)
			end
		end
		local paid = s.paid or 0
		local last = (s.seams + 1) == E.qualitySeams[q]
		pcall(function()
			local Guidance = require(Beta.Guidance)
			if type(Guidance) == "table" and type(Guidance.seamBroke) == "function" then
				Guidance.seamBroke(player, if last then "node" else "ore")
			end
		end)
		s.seams += 1
		if last then
			m:SetAttribute("Spent",true)
			require(script.Parent.BetaServer.DiverIntro).breakOre(player,m)
			-- 2026-12-19: node EXP is paid through the checkpoints above, not as a lump at the final break.
			-- PASS 181: the node wears through, then breaks. A stump of the same part stays 2 seconds, the top
			-- goes into big light slabs that tumble, land and fade. Look and sound only: no reward, no hit change.
			local info = Break.cut(m)
			if info then
				print(string.format("[Ore] %s broke: %d slabs, tumble %.2f s, fade after %.1f s, stump %.1f s, respawn %.0f s",
					m.Name, info.pieces, info.tumble, info.sit, info.stump, m:GetAttribute("RespawnSeconds") or 0))
			end
			s.visible(false)
		end
		print(string.format("[Ore] %s seam %d of %d paid %d shards in %d rolls, %d swings", m.Name, s.seams, E.qualitySeams[q], paid, #marks, s.hits))
		s.hits = 0
		s.seamHealth = seamHealthOf(q, s.healthMult)
		s.health = s.seamHealth
		s.rolled = {}
		s.paid = 0
		s.copyRolled = false
		-- The next seam starts at the same total HP as the previous seam ended.
		setBar(s, if last then 0 else 1)
		if last then
			task.delay(m:GetAttribute("RespawnSeconds"),respawn,s)
		else
			task.delay(E.oreResetDelay,function() if s.hits == 0 then stage(s,0) end end)
		end
		-- PASS 183: her Luck raises the chance of the core, relative and never added: strength = Luck / (Luck + k).
		if last and math.random() < GemkinMine.rareChance(E.coreChance[q], swing) then core(s,player) end
	end
	return true
end

local function grade(p,id)
	local row = Roster.byId[id]
	if row and p.cards and p.cards.met and p.cards.met[id] then
		return Roster.tierRank[row.rarity]
	end
end
local function join(player)
	local p = Save.profile(player)
	if not ready(player) then return end
	p.idle = p.idle or {}
	p.team = p.team or {}
	p.idle.copies = p.idle.copies or {}
	sessions[player] = {profile=p}
end
function Ore.assign(player,m,ids)
	local session = sessions[player]
	if not session or not ready(player) then return false end
	local p = session.profile
	local idle = p.idle
	if m == nil then
		p.team, idle.ore, session.active = {},nil,nil
		return true
	end
	local s = states[m]
	if not s or not near(player,s.t) or not Ore.onMap(m) then return false end
	local team, seen = {}, {}
	if ids == nil then
		for _,g in Roster.all do
			local rank = grade(p,g.id)
			if rank then table.insert(team,{id=g.id,grade=rank}) end
		end
		table.sort(team,function(a,b) return a.grade>b.grade end)
		while #team>E.idleTeamMax do table.remove(team) end
	else
		if type(ids) ~= "table" then return false end
		for _,id in ipairs(ids) do
			if #team>=E.idleTeamMax or type(id)~="string" or seen[id] then return false end
			local rank = grade(p,id)
			if not rank then return false end
			seen[id]=true
			table.insert(team,{id=id,grade=rank})
		end
	end
	if #team==0 then return false end
	p.team, idle.ore, session.active = team,m.Name,nil
	idle.copies[m.Name] = idle.copies[m.Name] or {used=0}
	return true
end
function Ore.onMap(m)
	return Config.Warp.Places[m:GetAttribute("Map")] == game.PlaceId
end
local function tickTeam(player,session,dt)
	local p = session.profile
	local idle = p.idle
	local s = index[idle.ore]
	if not s or not ready(player) or not Ore.onMap(s.m) or s.m:GetAttribute("Spent") then
		session.active=nil
		return
	end
	local copy = idle.copies[idle.ore]
	if not copy then return end
	if copy.refill then
		if not E.idleOreReset or workspace:GetServerTimeNow()<copy.refill then return end
		copy.used,copy.refill=0,nil
	end
	local workers = 0
	for _,g in ipairs(p.team) do
		local rank=grade(p,g.id)
		if rank then
			g.grade=rank
			if E.idleGrades[rank]>=s.q then workers+=Growth.share(p,g.id) end
		end
	end
	if workers==0 then session.active=nil return end
	if not session.active then session.active=true return end
	local rate=E.quality[s.q]*math.min(E.idleCap,workers)
	local remaining=E.idleCapacity[s.q]-copy.used
	local earned=math.min(remaining,dt*rate)
	copy.used+=earned
	idle.worked=(idle.worked or 0)+earned/rate
	idle.fraction=(idle.fraction or 0)+earned
	local amount=math.floor(idle.fraction)
	if amount>0 then
		idle.fraction-=amount
		Wallet.add(player,"shards",amount,"idle ore")
	end
	if earned>=remaining then
copy.refill=workspace:GetServerTimeNow()+s.m:GetAttribute("RespawnSeconds")*Growth.refill(p)
		session.active=nil
	end
end
-- PASS 186: the folder is waited for, and a place without one skips the ore system cleanly
local oreFolder = workspace:WaitForChild("HG_Ores", 30)
if not oreFolder then
	warn("[Ore] Workspace.HG_Ores is missing: no ore nodes this place")
end
for _,m in (oreFolder and oreFolder:GetChildren() or {}) do
	if not m:IsA("Model") or not m:GetAttribute("OreType") or states[m] then continue end
	local t=m:FindFirstChild("Trigger")
	if not t then
		for _,v in m:GetChildren() do
			if v:IsA("BasePart") and v:GetAttribute("OreType") then t=v break end
		end
	end
	local s={m=m,t=t,q=m:GetAttribute("Quality")}
	local anchorPos = (t or m):IsA("BasePart") and (t or m).Position or m:GetPivot().Position
	local band = bandOf(anchorPos)
	s.band = band.index
	s.healthMult = band.healthMult
	s.hitsMult = band.hitsMult
	s.expPaidNode = 0
	s.visible=Art.dress(m,t,s.q)
	states[m],index[m.Name]=s,s
	respawn(s)
end
Players.PlayerAdded:Connect(join)
Players.PlayerRemoving:Connect(function(player) sessions[player]=nil end)
for _,player in Players:GetPlayers() do task.spawn(join,player) end
game:GetService("RunService").Heartbeat:Connect(function(dt)
	for player,session in sessions do tickTeam(player,session,dt) end
end)
local remote=Instance.new("RemoteEvent")
remote.Name="OreTeam"
remote.OnServerEvent:Connect(function(player,m,ids)
	local session=sessions[player]
	if not session then return end
	local now=os.clock()
	if session.nextRequest and session.nextRequest>now then return end
	session.nextRequest=now+Config.hitInterval
	if states[m] and ids==nil and session.profile.idle.ore==m.Name then m=nil end
	if Ore.assign(player,m,ids) then
		Save.toast(player,if m then "Mining team assigned" else "Mining team stopped")
	end
end)
remote.Parent=RS
return Ore

