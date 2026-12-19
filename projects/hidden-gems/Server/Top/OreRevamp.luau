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
local function numberAttr(v)
	if type(v) == "number" then
		return v
	end
	if type(v) == "string" then
		return tonumber(v)
	end
	return nil
end
local function respawnSeconds(m)
	local n = numberAttr(m and m:GetAttribute("RespawnSeconds")) or 60
	if n ~= n or n == math.huge or n == -math.huge or n <= 0 then
		return 60
	end
	return n
end
local function gradeNumber(letter)
	if type(letter) ~= "string" then
		return 1
	end
	local want = string.upper(letter)
	local names = Config.gradeNames
	if type(names) == "table" then
		for i, name in ipairs(names) do
			if type(name) == "string" and string.upper(name) == want then
				return i
			end
		end
	end
	return 1
end
local function qualityOf(m)
	local raw = m and m:GetAttribute("Quality")
	local n = numberAttr(raw)
	if n == nil then
		local gn = numberAttr(m and m:GetAttribute("GradeNumber"))
		if gn ~= nil then
			n = gn
		else
			n = gradeNumber(m and m:GetAttribute("Grade"))
		end
	end
	if n ~= n or n == math.huge or n == -math.huge then
		n = 1
	end
	n = math.floor(n)
	local count = type(Config.gradeNames) == "table" and #Config.gradeNames or 5
	if n < 1 then
		n = 1
	elseif n > count then
		n = count
	end
	return n
end
local function near(player, t)
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	return root and root:IsA("BasePart") and hum and hum.Health > 0 and (root.Position-t.Position).Magnitude <= E.oreReach
end
local function ready(player)
	local status = player:GetAttribute("HG_SaveState")
	return player.Parent == Players and (status == "ready" or status == "retry" or status == "test")
end
local function stage(s, value)
	s.t:SetAttribute("DamageStage",value)
	s.m:SetAttribute("DamageStage",value)
end
-- PASS 184: a slim health bar floats over the node, in place of the old dot row. One BillboardGui a node and
-- no particles: a dark stone frame and a pale mineral fill that falls as the seam wears, drawn only inside
-- reach (MaxDistance), in the same soft palette as the ore art. The break stages and the crack stay.
local TweenService = game:GetService("TweenService")
local bars = {}
local BAR_PALE = Color3.fromRGB(240, 237, 230)

local function paleOf(q)
	local oreArt = if type(E) == "table" and type(E.oreArt) == "table" then E.oreArt else {}
	local tints = if type(oreArt.tints) == "table" then oreArt.tints else {}
	local tint = if type(q) == "number" and q == q then tints[q] else nil
	if typeof(tint) ~= "Color3" then
		tint = BAR_PALE
	end
	return BAR_PALE:Lerp(tint, 0.35)
end

local function barFor(s)
	if type(s) ~= "table" then
		return nil
	end
	local gui = if s.m ~= nil then bars[s.m] else nil
	if gui and gui.Parent then
		return gui
	end
	local t = s.t
	if not t or not t.Parent then
		return nil
	end
		-- one bar a node: drop any older one under the same trigger before the new one goes in
	for _, old in ipairs(t:GetChildren()) do
		if old:IsA("BillboardGui") and old.Name == "HG_OreHealth" then
			old:Destroy()
		end
	end
	local oreBar = if type(E) == "table" and type(E.oreBar) == "table" then E.oreBar else {}
	local rawWidth = oreBar.width
	local width = if type(rawWidth) == "number" and rawWidth == rawWidth and rawWidth > 0 then rawWidth else 74
	local rawHeight = oreBar.height
	local height = if type(rawHeight) == "number" and rawHeight == rawHeight and rawHeight > 0 then rawHeight else 9
	local reach = if type(E) == "table" and type(E.oreReach) == "number" and E.oreReach == E.oreReach and E.oreReach > 0 then E.oreReach else 8
	gui = Instance.new("BillboardGui")
	gui.Name = "HG_OreHealth"
	gui.AlwaysOnTop = false
	gui.LightInfluence = 0
	gui.MaxDistance = reach + 4
	gui.StudsOffsetWorldSpace = Vector3.new(0, 3.2, 0)
	gui.Size = UDim2.fromOffset(width, height)
	gui.Enabled = true

	local frame = Instance.new("Frame")
	frame.Name = "Frame"
	frame.Size = UDim2.fromScale(1, 1)
	local oreArt = if type(E) == "table" and type(E.oreArt) == "table" then E.oreArt else {}
	frame.BackgroundColor3 = if typeof(oreArt.rock) == "Color3" then oreArt.rock else BAR_PALE
	frame.BackgroundTransparency = 0.2
	frame.BorderSizePixel = 0
	frame.ClipsDescendants = true
	frame.Parent = gui
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(1, 0)
	corner.Parent = frame
	local ring = Instance.new("UIStroke")
	ring.Color = BAR_PALE
	ring.Thickness = 1
	ring.Transparency = 0.7
	ring.Parent = frame

	local fill = Instance.new("Frame")
	fill.Name = "Fill"
	fill.Size = UDim2.fromScale(1, 1)
	fill.BackgroundColor3 = paleOf(s.q)
	fill.BorderSizePixel = 0
	fill.Parent = frame
	local inner = Instance.new("UICorner")
	inner.CornerRadius = UDim.new(1, 0)
	inner.Parent = fill

	gui.Parent = t
	bars[s.m] = gui
	return gui
end

-- the fill falls smoothly, on the same TweenService ease the ore art pulses with
local function setBar(s, fraction, instant)
	local gui = barFor(s)
	if not gui or type(s) ~= "table" then
		return
	end
	local frame = gui:FindFirstChild("Frame")
	local fill = frame and frame:FindFirstChild("Fill")
	if not fill then
		return
	end
	local rawFraction = if type(fraction) == "number" and fraction == fraction and fraction ~= math.huge and fraction ~= -math.huge then fraction else 1
	local target = UDim2.fromScale(math.clamp(rawFraction, 0, 1), 1)
	if s.barTween and typeof(s.barTween) == "Instance" then
		s.barTween:Cancel()
	end
	if instant then
		fill.Size = target
		return
	end
	s.barTween = TweenService:Create(fill, TweenInfo.new(0.18, Enum.EasingStyle.Sine, Enum.EasingDirection.Out), { Size = target })
	s.barTween:Play()
end

-- a small flash when a drop rolls: the fill brightens, then eases back to the pale mineral colour
local function flashBar(s)
	local gui = bars[s.m]
	local frame = gui and gui:FindFirstChild("Frame")
	local fill = frame and frame:FindFirstChild("Fill")
	if not fill then
		return
	end
	fill.BackgroundColor3 = Color3.fromRGB(255, 252, 242)
	TweenService:Create(fill, TweenInfo.new(0.4, Enum.EasingStyle.Sine, Enum.EasingDirection.Out), { BackgroundColor3 = paleOf(s.q) }):Play()
end

local function showBar(s, on)
	local gui = bars[s.m]
	if gui and gui.Parent then
		gui.Enabled = on
	end
end

-- the pool of one seam: the grade's pool spread over the seams the node takes
local function seamHealthOf(q)
	local rawPool = if type(E.oreHealth) == "table" then E.oreHealth[q] else nil
	local pool = if type(rawPool) == "number" and rawPool == rawPool and rawPool ~= math.huge and rawPool ~= -math.huge and rawPool > 0 then rawPool else 120
	local rawSeams = if type(E.qualitySeams) == "table" then E.qualitySeams[q] else nil
	local seamsRaw = if type(rawSeams) == "number" and rawSeams == rawSeams and rawSeams ~= math.huge and rawSeams ~= -math.huge then rawSeams else 1
	local seams = math.max(1, seamsRaw)
	return pool / seams
end

local function fractionOf(s)
	if type(s) ~= "table" then
		return 0
	end
	local seamHealth, health = s.seamHealth, s.health
	if type(seamHealth) ~= "number" or seamHealth ~= seamHealth or seamHealth <= 0 or seamHealth == math.huge then
		return 0
	end
	if type(health) ~= "number" or health ~= health or health == math.huge or health == -math.huge then
		return 0
	end
	return math.clamp(health / seamHealth, 0, 1)
end

local function reset(s)
	s.hits = 0
	s.seamHealth = seamHealthOf(s.q)
	s.health = s.seamHealth
	s.rolled = {}
	s.paid = 0
	s.copyRolled = false
	stage(s,0)
	setBar(s, 1, true)
end
local function respawn(s)
	if type(s) ~= "table" or typeof(s.m) ~= "Instance" then
		return
	end
	s.seams = 0
	-- PASS 188: the next break of this node pays its Glimmer again
	s.glimmerPaid = false
	reset(s)
	-- PASS 183: a node that comes back starts her at full speed again
	GemkinMine.clearWork(s.m)
	s.m:SetAttribute("Spent",false)
	Break.clear(s.m)
	if type(s.visible) == "function" then s.visible(true) end
	showBar(s, true)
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
	task.delay(respawnSeconds(s.m), function()
		if prompt.Parent then prompt:Destroy() end
		if lander and lander.Parent ~= Players then s.core = nil end
	end)
end

local function grant(p,key,n)
	if type(p) ~= "table" or type(key) ~= "string" then return end
	if type(p.inventory) ~= "table" then p.inventory = {} end
	if type(n) ~= "number" or n ~= n or n == math.huge or n == -math.huge then n = 0 end
	local have = p.inventory[key]
	if type(have) ~= "number" or have ~= have or have == math.huge or have == -math.huge or have < 0 then have = 0 end
	p.inventory[key] = have + n
end

-- PASS 184: the seam pays four times, at 75, 50, 25 and 0 per cent of its health left. The first three pay a
-- fifth of the seam's shards each and a quarter of its fragment chance; the fourth pays what is left, plus her
-- copy roll. Every roll fires once a seam (s.rolled), and a reset clears the flags.
local function payRoll(s, player, m, index, swing, isLastSeam)
	local q = s.q
	local p = Save.profile(player)
	local rate = E.qualityShardRate[q] or 5
	local shards
	if index >= 4 then
		shards = math.max(0, rate - (s.paid or 0))
	else
		shards = math.floor(rate * ((E.oreHealthShares and E.oreHealthShares[index]) or 0.2) + 0.5)
	end
	if shards > 0 then
		s.paid = (s.paid or 0) + shards
		Wallet.add(player, "shards", shards, if index >= 4 then "ore seam" else "ore seam drop")
	end
	-- PASS 186: one fragment roll a seam, at the last mark, at the table's own chance. Quartering it over the
	-- four marks let a grade III to V seam pay nothing.
	local chance = (E.fragmentChance and E.fragmentChance[q]) or 0
	if index >= 4 and chance > 0 and math.random() < chance then
		grant(p, "fragment:" .. tostring(m:GetAttribute("Variant")), (E.fragmentPay and E.fragmentPay[q]) or 1)
	end
	-- PASS 185: one copy roll a node, on the last seam's 0 per cent mark, so two copies from one node cannot happen
	if isLastSeam and index >= 4 and not s.copyRolled then
		s.copyRolled = true
		if math.random() < GemkinMine.rareChance((E.copyNodeChance and E.copyNodeChance[q]) or 0.01, swing or {}) then
			local found = Pools.roll(m)
			if found then
				grant(p, "copy:" .. found, 1)
				-- PASS 186: a copy the pack has never met is marked met here, or she can never be set to mine
				if type(p) == "table" then
					p.cards = if type(p.cards) == "table" then p.cards else {}
					p.cards.met = if type(p.cards.met) == "table" then p.cards.met else {}
					p.cards.met[found] = true
				end
			end
		end
	end
	flashBar(s)
end
function Ore.hit(player,m)
	local s = states[m]
	if not s or not ready(player) or not near(player,s.t) or m:GetAttribute("Spent") then return false end
	local q = s.q
	local p = Save.profile(player)
	-- PASS 186: a pick gate. I and II take pick 1, III pick 3, IV pick 4, V pick 5 (pick 6 works too),
	-- so a starter pick cannot mine a grade III or higher node.
	local rawNeed = E.pickByGrade and E.pickByGrade[q]
	local pickNeed = tonumber(rawNeed) or 1
	if pickNeed ~= pickNeed or pickNeed == math.huge or pickNeed == -math.huge or pickNeed < 1 then
		pickNeed = 1
	end
	pickNeed = math.floor(pickNeed)
	local rawPick = if type(p) == "table" then p.pick else nil
	local ownedPick = if type(rawPick) == "number" and rawPick == rawPick and rawPick ~= math.huge and rawPick ~= -math.huge then rawPick else 1
	if ownedPick < pickNeed then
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
	-- the face keeps its three break stages, driven by the health the seam has lost
	stage(s,math.min(E.oreStages,math.floor((1 - fractionOf(s)) * E.oreStages)))
	-- every mark the health has passed pays once. isLastSeam is the one place a copy can roll.
	local isLastSeam = (s.seams + 1) >= (E.qualitySeams[q] or 1)
	local marks = E.oreHealthMarks or { 0.75, 0.5, 0.25, 0 }
	for index, mark in ipairs(marks) do
		if not s.rolled[index] and s.health <= s.seamHealth * mark + 1e-6 then
			s.rolled[index] = true
			payRoll(s, player, m, index, swing, isLastSeam)
		end
	end
	setBar(s, fractionOf(s))
	-- the old swing count is the ceiling: reaching it finishes the seam and pays what is left
	local ceiling = E.qualityHits[q] or 3
	if s.health <= 0 or s.hits >= ceiling then
		-- PASS 186: the ceiling swing spends the rest of the seam, so the bar always finishes at zero
		s.health = 0
		setBar(s, 0, true)
		for index = 1, #marks do
			if not s.rolled[index] then
				s.rolled[index] = true
				payRoll(s, player, m, index, swing, isLastSeam)
			end
		end
		local paid = s.paid or 0
		s.seams += 1
		local last = s.seams == E.qualitySeams[q]
		if last then
			m:SetAttribute("Spent",true)
		-- PASS 188: a finished node pays Glimmer by grade, once a break and never per seam. s.glimmerPaid is
		-- cleared only in respawn, so a re-armed node cannot pay twice for the same break.
		local nodePay = (E.nodeGlimmer and E.nodeGlimmer[q]) or 0
		if nodePay > 0 and not s.glimmerPaid then
			s.glimmerPaid = true
			Wallet.add(player, "glimmer", nodePay, "ore node")
		end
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
		s.seamHealth = seamHealthOf(q)
		s.health = s.seamHealth
		s.rolled = {}
		s.paid = 0
		s.copyRolled = false
		-- PASS 186: a broken node keeps its bar at zero; a seam halfway keeps it full for the next seam
		setBar(s, if last then 0 else 1, true)
		if last then
			showBar(s, false)
			task.delay(respawnSeconds(m),respawn,s)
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
	if row and type(p) == "table" and type(p.cards) == "table" and type(p.cards.met) == "table" and p.cards.met[id] then
		return Roster.tierRank[row.rarity]
	end
end
local function join(player)
	local p = Save.profile(player)
	if type(p) ~= "table" or not ready(player) then return end
	if type(p.idle) ~= "table" then p.idle = {} end
	if type(p.team) ~= "table" then p.team = {} end
	if type(p.idle.copies) ~= "table" then p.idle.copies = {} end
	sessions[player] = {profile=p}
end
function Ore.assign(player,m,ids)
	local session = sessions[player]
	if not session or not ready(player) then return false end
	local p = session.profile
	if type(p) ~= "table" then return false end
	local idle = p.idle
	if type(idle) ~= "table" or type(idle.copies) ~= "table" then return false end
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
	if typeof(m) ~= "Instance" then
		return false
	end
	local warp = if type(Config) == "table" then Config.Warp else nil
	local places = if type(warp) == "table" and type(warp.Places) == "table" then warp.Places else {}
	local key = m:GetAttribute("Map")
	return type(key) == "string" and places[key] == game.PlaceId
end
local function tickTeam(player,session,dt)
	local p = session.profile
	if type(p) ~= "table" then return end
	local idle = p.idle
	if type(idle) ~= "table" or type(idle.copies) ~= "table" then return end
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
	for _,g in ipairs(if type(p.team) == "table" then p.team else {}) do
		if type(g) ~= "table" then continue end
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
copy.refill=workspace:GetServerTimeNow()+respawnSeconds(s.m)*Growth.refill(p)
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
	local s={m=m,t=t,q=qualityOf(m)}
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

