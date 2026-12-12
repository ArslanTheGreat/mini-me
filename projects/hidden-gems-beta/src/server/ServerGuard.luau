--!nonstrict
-- ServerScriptService/BetaServer/ServerGuard
-- Pass 115. A real player in a friend's Studio died about a second after every spawn. The place already knew this
-- fault: TestHarness (pass 103) recorded that a character rig with no Motor6D joints has no neck, and a Humanoid
-- with RequiresNeck still on kills itself about a second after it appears. That fix was Studio only, so a player
-- whose rig differs from the owner's lost the race and died over and over.
--
-- This module does the same repair on EVERY server, for EVERY player, and it also handles the two other ways a
-- spawn can kill:
--   1. a character that comes up dead, or dies within a few seconds of spawning, gets a fresh character instead of
--      a death loop (counted, with one log line each time);
--   2. a character that lands below the dead line is moved to the village spawn ground, not left to fall;
--   3. every SpawnLocation that is not the village spawn, or that sits under the map, is turned off before a
--      player can use it (hidden, never deleted).
-- Nothing here writes a character's position while it is standing on ground, so a player is never moved.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local Guard = {}

local VILLAGE_SPAWN = Vector3.new(4000, 3.5, 812)
local DEAD_LINE = -60          -- a character below this is out of the world
local GRACE = 6                -- seconds after spawn in which a death is treated as a spawn fault
local SPAM = 3                 -- deaths closer together than this count as a loop
local MAX_FIXES = 3            -- fresh characters per player before we stop and log loudly

local deaths = {}              -- [player] = { n = number, at = os.clock }
local fixes = {}               -- [player] = number of fresh characters granted

local function log(line)
	print("[Guard] " .. line)
end

local function villageSpawn(): BasePart?
	local town = workspace:FindFirstChild("HG_Town_G0")
	local props = town and town:FindFirstChild("HG_Town_G9_Props")
	local spawn = props and props:FindFirstChild("HG_Spawn")
	if spawn and spawn:IsA("BasePart") then
		return spawn
	end
	return nil
end

-- Turn off every spawn that can drop a player into the void. Hidden, not deleted: the part stays in the place.
function Guard.fixSpawns()
	local good = villageSpawn()
	local off = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("SpawnLocation") and d.Enabled then
			local under = d.Position.Y < DEAD_LINE
			local farAway = (d.Position - VILLAGE_SPAWN).Magnitude > 400
			if under or farAway or (good and d ~= good) then
				d.Enabled = false
				d.Neutral = false
				off += 1
				log(string.format("spawn off: %s at %.0f,%.0f,%.0f (%s)",
					d:GetFullName(), d.Position.X, d.Position.Y, d.Position.Z,
					if under then "under the map" elseif farAway then "far from the village" else "not the village spawn"))
			end
		end
	end
	if good then
		good.Enabled = true
		good.Neutral = true
		log(string.format("the village spawn is the only one on: %s at %.1f,%.1f,%.1f",
			good:GetFullName(), good.Position.X, good.Position.Y, good.Position.Z))
	else
		log("WARNING: no village spawn found, the guard leaves the spawns as they are")
	end
	return off
end

local function moveToVillage(char)
	local root = char:FindFirstChild("HumanoidRootPart")
	if not root then
		return false
	end
	local spot = villageSpawn()
	local target = spot and (spot.Position + Vector3.new(0, 4, 0)) or (VILLAGE_SPAWN + Vector3.new(0, 4, 0))
	root.AssemblyLinearVelocity = Vector3.zero
	root.CFrame = CFrame.new(target)
	log(string.format("%s fell to y %.0f, put back on the village ground at %.0f,%.0f,%.0f",
		char.Name, root.Position.Y, target.X, target.Y, target.Z))
	return true
end

local function fixRig(char)
	local h = char:FindFirstChildOfClass("Humanoid")
	if not h then
		return nil
	end
	-- the pass-103 fault: no neck, so the Humanoid kills itself about a second after it appears
	local hadNeck = h.RequiresNeck
	h.RequiresNeck = false
	if h.MaxHealth < 100 then
		h.MaxHealth = 100
	end
	if h.Health <= 0 then
		h.Health = h.MaxHealth
	end
	if hadNeck then
		log(string.format("%s: RequiresNeck off, hp %.0f of %.0f", char.Name, h.Health, h.MaxHealth))
	end
	return h
end

local function watch(player)
	local function onCharacter(char)
		local born = os.clock()
		local h = fixRig(char)
		if not h then
			return
		end
		-- the spawn fault shows as a death in the first seconds, again and again
		h.Died:Connect(function()
			local rec = deaths[player]
			if not rec or os.clock() - rec.at > SPAM then
				rec = { n = 0, at = os.clock() }
				deaths[player] = rec
			end
			rec.n += 1
			rec.at = os.clock()
			local age = os.clock() - born
			local root = char:FindFirstChild("HumanoidRootPart")
			local where = root and string.format("%.0f,%.0f,%.0f", root.Position.X, root.Position.Y, root.Position.Z) or "no root"
			log(string.format("%s DIED after %.1f s at %s, health %.0f, death #%d in this loop",
				player.Name, age, where, h.Health, rec.n))
			if age <= GRACE then
				local n = (fixes[player] or 0) + 1
				fixes[player] = n
				if n <= MAX_FIXES then
					task.delay(1, function()
						if player.Parent and player.Character ~= char then
							return
						end
						log(string.format("%s died at spawn (%d of %d), giving a fresh character", player.Name, n, MAX_FIXES))
						pcall(function()
							player:LoadCharacter()
						end)
					end)
				else
					log(string.format("%s: %d spawn deaths, stopped giving fresh characters, the spawn itself needs a look",
						player.Name, n))
				end
			end
		end)
		-- a character that lands outside the world is put back, once
		task.spawn(function()
			local checked = 0
			while checked < 40 do
				task.wait(0.5)
				checked += 1
				local root = char:FindFirstChild("HumanoidRootPart")
				if not root or not char.Parent or (h and h.Health <= 0) then
					return
				end
				if root.Position.Y < DEAD_LINE then
					moveToVillage(char)
					return
				end
			end
		end)
	end

	if player.Character then
		task.defer(onCharacter, player.Character)
	end
	player.CharacterAdded:Connect(onCharacter)
end

function Guard.state(player)
	return { deaths = (deaths[player] or {}).n or 0, fixes = fixes[player] or 0 }
end

function Guard.start()
	Guard.fixSpawns()
	-- the spawns are fixed once more as each player arrives: a spawn script may have re-enabled one since boot
	Players.PlayerAdded:Connect(function(player)
		Guard.fixSpawns()
		-- Pass 115: a natural respawn does NOT pick a new spawn: it goes back to the spawn the player came in on.
		-- Measured today: the real character came in at 4016,-112,412, the under-map spawn, and every death went
		-- straight back there. Pinning the respawn to the village spawn is what ends the loop.
		local good = villageSpawn()
		if good then
			player.RespawnLocation = good
			log(string.format("%s respawn pinned to %s at %.1f,%.1f,%.1f", player.Name,
				good:GetFullName(), good.Position.X, good.Position.Y, good.Position.Z))
		end
		watch(player)
		log(string.format("%s joined, spawns checked, rig will be repaired on every character", player.Name))
	end)
	for _, player in ipairs(Players:GetPlayers()) do
		watch(player)
	end
	log(string.format("ready: %d player(s) watched, dead line %.0f, grace %.0f s, respawn of a player who dies at spawn on",
		#Players:GetPlayers(), DEAD_LINE, GRACE))
	if RunService:IsStudio() then
		log("Studio: TestHarness still runs as well and turns RequiresNeck off for test characters")
	end
end

return Guard
