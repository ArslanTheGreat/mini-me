--!nonstrict
-- ReplicatedStorage/Shared/Landing
-- Pass 164: landing tiers, fall damage and the health flash, the last offline item on the owner's list.
--
-- THE RULES ONLY. No art.
--   The tiers are chosen by the speed the character hits the ground with, in studs per second. The thresholds are
--   not guesses: an R15 with JumpPower 50 leaves the ground at 50 and lands at about 50, so a normal jump is the
--   top of the small tier. The gravity on this place is 196.2, so a jump reaches 50^2 / (2 * 196.2) = 6.4 studs;
--   three times that height, 19.1 studs, is reached at sqrt(2 * 196.2 * 19.1) = 86.6 studs/s, and that is the heavy
--   line at 87.
--
-- THREE TIERS
--   small  under 50:    a short settle, nothing else
--   medium 50 to 86:    a deeper settle and one dust puff at the feet
--   heavy  87 and over: a full crouch, two puffs and a small camera dip
--
-- FALL DAMAGE
--   Heavy only. 5 at the line, then 0.5 for every stud per second above it, capped at 60. The cap is under the 100
--   a full health bar holds, so one fall can never kill a player who lands at full health, and the cap is reached at
--   207 studs/s, about a 109 stud fall. Below the medium tier there is no damage at all.
--
-- THE FLASH
--   One red pulse per drop in health, and none on a heal or when health is unchanged. The strength is the drop over
--   40, held between 0.35 and 1, and it fades over 0.45 s. It touches the health bar's colour and nothing else: no
--   overlay, no second bar, no full screen tint.
--
-- DEATH
--   Health at zero counts one death, waits 4 s, then respawns with one burst at the feet. The counter is a field on
--   the profile the game already saves - `profile.deaths`, beside `cores` and `wallet` - so it goes through
--   `Save.save` and the same DataStore key as everything else. There is no second store.

local Landing = {}

Landing.CFG = {
	on = true,
	small = 50, -- speed down at the top of the small tier
	medium = 87, -- speed down at the heavy line
	settle = { small = 0.12, medium = 0.28, heavy = 0.55 },
	crouch = { small = 0.0, medium = 1.2, heavy = 3.0 },
	puffs = { small = 0, medium = 1, heavy = 2 },
	cameraDip = { small = 0.0, medium = 0.0, heavy = 0.9 },
	damage = { atLine = 5, slope = 0.5, cap = 60, from = 87 },
	flash = { time = 0.45, lowest = 0.35, full = 40, colour = { 255, 60, 54 } },
	death = { respawn = 4.0, burst = 1, key = "deaths" },
}

Landing.TIERS = { "none", "small", "medium", "heavy" }

-- The tier for a speed down, in studs per second. With the flag off every landing is "none".
function Landing.classify(speedDown): string
	if not Landing.CFG.on then
		return "none"
	end
	local s = tonumber(speedDown) or 0; if s ~= s or math.abs(s) == math.huge then return "none" end
	s = math.abs(s)
	if s >= Landing.CFG.medium then
		return "heavy"
	elseif s >= Landing.CFG.small then
		return "medium"
	end
	return "small"
end

-- What the tier does: settle time, how far to crouch, how many puffs, how far the camera dips.
function Landing.effect(tier)
	local C = Landing.CFG
	if tier == "none" or not C.on then
		return { settle = 0, crouch = 0, puffs = 0, cameraDip = 0 }
	end
	return {
		settle = C.settle[tier] or 0,
		crouch = C.crouch[tier] or 0,
		puffs = C.puffs[tier] or 0,
		cameraDip = C.cameraDip[tier] or 0,
	}
end

-- The damage for a speed down. Zero below the heavy line, 5 at it, 0.5 more per stud per second above it, capped.
function Landing.damage(speedDown): number
	local C = Landing.CFG
	if not C.on then
		return 0
	end
	local s = tonumber(speedDown) or 0; if s ~= s or math.abs(s) == math.huge then return 0 end
	s = math.abs(s)
	if s < C.damage.from then
		return 0
	end
	return math.min(C.damage.cap, C.damage.atLine + (s - C.damage.from) * C.damage.slope)
end

-- One health change in, one pulse out: strength and how long it lasts, or nil for nothing at all.
-- A drop fires once; a heal, or the same health, fires nothing.
function Landing.flash(before, after)
	local C = Landing.CFG
	if not C.on or before == nil or after == nil then
		return nil
	end
	local b = tonumber(before); local a = tonumber(after); if b == nil or a == nil or b ~= b or a ~= a or math.abs(b) == math.huge or math.abs(a) == math.huge then return nil end
	local drop = b - a
	if drop <= 0 then
		return nil
	end
	return {
		strength = math.clamp(drop / C.flash.full, C.flash.lowest, 1),
		time = C.flash.time,
		colour = C.flash.colour,
	}
end

-- How far the fall was, in studs, from the speed down. The doc uses it to show the cap height.
function Landing.heightFor(speedDown): number
	local s = tonumber(speedDown) or 0; if s ~= s or math.abs(s) == math.huge then return 0 end; return (math.abs(s) ^ 2) / (2 * 196.2)
end

-- ---------------------------------------------------------------- the place side
-- The rules above are pure and tested. Below is the wire-up: it reads a landing, sets the humanoid's health, counts
-- a death on the profile the game already saves, and hands the client one pulse. Nothing here draws anything.

local RunService = game:GetService("RunService")
local _Players = game:GetService("Players")

local watched = {} -- player -> { lastY, falling, deaths, flashing }
Landing.watched = watched
local cleanupBound = false

local function profile(player)
	local ok, Save = pcall(function()
		return require(game:GetService("ServerScriptService"):WaitForChild("BetaServer"):WaitForChild("Save"))
	end)
	if not ok or not Save then
		return nil, nil
	end
	return Save.profile(player), Save
end

-- The death counter is a field on the saved profile, so it goes through the same key and the same revision guard.
function Landing.countDeath(player): number
	local p, Save = profile(player)
	if not p then
		return 0
	end
	local key = Landing.CFG.death.key
	local prev = tonumber(p[key]) or 0
	if prev ~= prev or math.abs(prev) == math.huge or prev < 0 then prev = 0 end
	p[key] = math.floor(prev) + 1
	player:SetAttribute("HG_Deaths", p[key])
	if Save then
		Save.save(player) -- the same store, the same key: profile.deaths rides with cores and wallet
	end
	return p[key]
end

-- On the server: health at zero gives one death, one respawn timer and one burst.
function Landing.died(player, character)
	if not Landing.CFG.on then
		return
	end
	local state = watched[player]
	if not state or state.dying or state.character ~= character then
		return
	end
	state.dying = true
	local deaths = Landing.countDeath(player)
	state.burst = Landing.CFG.death.burst
	character:SetAttribute("HG_RespawnAt", os.clock() + Landing.CFG.death.respawn)
	local myChar = character
	task.delay(Landing.CFG.death.respawn, function()
		if watched[player] ~= state or state.character ~= myChar then
			return
		end
		state.dying = false
		state.lastY = nil
		state.falling = false
		if myChar.Parent then
			myChar:SetAttribute("HG_Burst", state.burst)
		end
	end)
	print(string.format("[Landing] %s died, death %d, respawn in %.1f s", player.Name, deaths,
		Landing.CFG.death.respawn))
end

-- One landing: the tier, the effect and the damage, all from the speed down.
function Landing.landed(player, character, speedDown)
	if not Landing.CFG.on then
		return nil
	end
	local tier = Landing.classify(speedDown)
	local effect = Landing.effect(tier)
	local damage = Landing.damage(speedDown)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local caught = false
	if humanoid and damage > 0 then
		local now = os.clock()
		local dawnUntil = tonumber(player:GetAttribute("HG_DawnUntil")) or 0
		if dawnUntil ~= dawnUntil or math.abs(dawnUntil) == math.huge then dawnUntil = 0 end
		if now < dawnUntil and player:GetAttribute("HG_DawnFallReady") == true then
			caught = true
			damage = 0
			player:SetAttribute("HG_DawnFallReady", false)
			player:SetAttribute("HG_DawnFallUsed", now)
			print(string.format("[Landing] %s Dawn Hold caught the fall, no damage", player.Name))
		end
	end
	if humanoid and damage > 0 then
		local before = tonumber(humanoid.Health)
		if before ~= nil and before == before and math.abs(before) ~= math.huge then
			humanoid.Health = math.max(0, before - damage)
			player:SetAttribute("HG_Damage", damage)
			if humanoid.Health <= 0 then
				Landing.died(player, character)
			end
		end
	end
	return { tier = tier, effect = effect, damage = damage, caught = caught }
end

type WatchedState = {
	lastY: number?,
	falling: boolean,
	dying: boolean,
	deaths: number,
	burst: number,
	character: Instance?,
	fallSpeed: number?,
	connection: RBXScriptConnection?,
	stateConnection: RBXScriptConnection?,
	diedConnection: RBXScriptConnection?,
	addedConnection: RBXScriptConnection?,
	detach: (() -> ())?,
}

-- The one call the studio chat makes for landing and damage, on the server.
function Landing.start(player)
	if not Landing.CFG.on then
		return nil, "off"
	end
	if watched[player] then
		return watched[player]
	end
	local state: WatchedState = { lastY = nil, falling = false, dying = false, deaths = 0, burst = 0, character = nil }
	watched[player] = state
	local function detach()
		if state.connection then
			state.connection:Disconnect()
			state.connection = nil
		end
		if state.stateConnection then
			state.stateConnection:Disconnect()
			state.stateConnection = nil
		end
		if state.diedConnection then
			state.diedConnection:Disconnect()
			state.diedConnection = nil
		end
		if state.addedConnection then
			state.addedConnection:Disconnect()
			state.addedConnection = nil
		end
	end
	local character = player.Character or player.CharacterAdded:Wait()
	local function watch(char)
		detach()
		state.character = char
		state.lastY = nil
		state.falling = false
		state.fallSpeed = 0
		state.dying = false
		state.burst = 0
		local humanoid = char:WaitForChild("Humanoid")
		local root = char:WaitForChild("HumanoidRootPart")
		if state.character ~= char then
			return
		end
		state.lastY = root.Position.Y
		state.connection = RunService.Heartbeat:Connect(function()
			if not root.Parent or state.character ~= char then
				return
			end
			local vy = root.AssemblyLinearVelocity.Y
			if type(vy) == "number" and vy == vy and math.abs(vy) ~= math.huge and vy < 0 then
				state.fallSpeed = math.max(state.fallSpeed or 0, -vy)
			end
		end)
		state.stateConnection = humanoid.StateChanged:Connect(function(_, new)
			if state.character ~= char then
				return
			end
			if new == Enum.HumanoidStateType.Freefall then
				state.falling = true
				state.fallSpeed = 0
			elseif new == Enum.HumanoidStateType.Landed and state.falling then
				state.falling = false
				local vy = tonumber(root.AssemblyLinearVelocity.Y) or 0; if vy ~= vy or math.abs(vy) == math.huge then vy = 0 end
				local fall = tonumber(state.fallSpeed) or 0; if fall ~= fall or math.abs(fall) == math.huge or fall <= 0 then fall = math.abs(vy) end
				state.fallSpeed = 0
				Landing.landed(player, char, fall)
			end
		end)
		state.diedConnection = humanoid.Died:Connect(function()
			if state.character ~= char then
				return
			end
			Landing.died(player, char)
		end)
	end
	watch(character)
	state.detach = detach
	state.addedConnection = player.CharacterAdded:Connect(watch)
	-- Pass 11 round 15: a leaving player's watch, connections and table entry are cleared, so a long
	-- server does not keep every player who ever joined and their character signals cannot fire again.
	if not cleanupBound then
		cleanupBound = true
		_Players.PlayerRemoving:Connect(function(player)
			local leaving = watched[player]
			if leaving then
				if leaving.detach then
					leaving.detach()
				end
				watched[player] = nil
			end
		end)
	end
	return state
end

-- On the client: health changed, so one pulse, or nothing.
function Landing.flashFor(player, before, after)
	local pulse = Landing.flash(before, after)
	if not pulse then
		return nil
	end
	player:SetAttribute("HG_HealthFlash", pulse.strength)
	player:SetAttribute("HG_HealthFlashAt", os.clock())
	player:SetAttribute("HG_HealthFlashTime", pulse.time)
	return pulse
end

-- The one call the studio chat makes on the client for the flash.
function Landing.client(player)
	if not Landing.CFG.on then
		return nil, "off"
	end
	local humanoid = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	local last = humanoid and humanoid.Health
	if humanoid then
		humanoid.HealthChanged:Connect(function(now)
			Landing.flashFor(player, last, now)
			last = now
		end)
	end
	player.CharacterAdded:Connect(function(char)
		local h = char:WaitForChild("Humanoid")
		last = h.Health
		h.HealthChanged:Connect(function(now)
			Landing.flashFor(player, last, now)
			last = now
		end)
	end)
	return true
end

return Landing
