--!strict
-- Server boot. All rewards, upgrades and saves are decided here.
-- The client only displays replicated player attributes.
-- This is a module so the cloud Luau inspector can require and boot the exact same world;
-- Main.server only starts it in a live server.

local Players = game:GetService("Players")
-- Explicit even if a Studio save changed the service property: a missing character is
-- indistinguishable from an empty game to a player.
Players.CharacterAutoLoads = true
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local DataStoreService = game:GetService("DataStoreService")
local Debris = game:GetService("Debris")
local InsertService = game:GetService("InsertService")
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Atlas = require(Shared:WaitForChild("Atlas"))
local Cards = require(Shared:WaitForChild("Cards"))
local Configs = require(Shared:WaitForChild("Configs"))
local Cutscenes = require(Shared:WaitForChild("Cutscenes"))
local Deepworks = require(Shared:WaitForChild("Deepworks"))
local Juice = require(Shared:WaitForChild("Juice"))
local Mining = require(Shared:WaitForChild("Mining"))
local Muses = require(Shared:WaitForChild("Muses"))
local MuseSpotlight = require(Shared:WaitForChild("MuseSpotlight"))
local Persistence = require(Shared:WaitForChild("Persistence"))
local ToolCatalog = require(Shared:WaitForChild("ToolCatalog"))
local PickaxeFactory = require(script.Parent:WaitForChild("Pickaxe"))
local OriginalAssets = require(Shared:WaitForChild("OriginalAssets"))
local PropAssets = require(Shared:WaitForChild("PropAssets"))
local WorldMap = require(script.Parent:WaitForChild("WorldMap"))
local MapKit = require(script.Parent:WaitForChild("MapKit"))
local HollowLanterns = require(script.Parent:WaitForChild("HollowLanterns"))
local LostMeridian = require(script.Parent:WaitForChild("LostMeridian"))
local Archipelago = require(script.Parent:WaitForChild("Archipelago"))
local CrownIsle = require(script.Parent:WaitForChild("CrownIsle"))
local VolcanoIsle = require(script.Parent:WaitForChild("VolcanoIsle"))
local DayNight = require(script.Parent:WaitForChild("DayNight"))
local Characters = require(script.Parent:WaitForChild("Characters"))
local CinderCore = require(script.Parent:WaitForChild("CinderCore"))
local EndlessDescent = require(script.Parent:WaitForChild("EndlessDescent"))
local ToolFactory = require(script.Parent:WaitForChild("ToolFactory"))
local VehicleBay = require(script.Parent:WaitForChild("VehicleBay"))
local HubMap = require(script.Parent:WaitForChild("HubMap"))
local Cavern = require(script.Parent:WaitForChild("Cavern"))
local Wildlife = require(script.Parent:WaitForChild("Wildlife"))
local MythicalSightings = require(script.Parent:WaitForChild("MythicalSightings"))
local LivingWorld = require(script.Parent:WaitForChild("LivingWorld"))
local Abyss = require(Shared:WaitForChild("Abyss"))
local DescentPlan = require(Shared:WaitForChild("DescentPlan"))
local AbyssWorld = require(script.Parent:WaitForChild("AbyssWorld"))
local Survival = require(script.Parent:WaitForChild("Survival"))
local CompanionMiners = require(script.Parent:WaitForChild("CompanionMiners"))
local MuseSummon = require(script.Parent:WaitForChild("MuseSummon"))
local RegionNPCs = require(script.Parent:WaitForChild("RegionNPCs"))
-- The Edit preview must build the world even when a generated module is over Studio's
-- 200,000-character Source limit. The forge is cosmetic; its failure must not stop the
-- world, the veins or the preview. A live server with a valid catalog still runs it.
local forgeOk, AssetForgeRuntime = pcall(require, script.Parent:WaitForChild("AssetForgeRuntime"))
if not forgeOk then
	warn("[server] Asset forge module did not load; building the world without it: " .. tostring(AssetForgeRuntime))
	AssetForgeRuntime = {
		tag_tool = function() end,
		apply = function() return nil end,
	}
end
local Sfx = require(Shared:WaitForChild("Sfx"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))

local function new_sound(): Sound
	return Instance.new("Sound")
end
local TAPERED = Enum.RollOffMode.InverseTapered

local STORE_NAME = "HiddenGems_v1"
local SAVE_INTERVAL = Configs.saveInterval
local DEPOSIT_HITS = Configs.depositHits

-- A vein is a cluster, not a block. The target core is one slim faceted body; eight shards
-- fan out of it and three rock jaws grip the base, so the seam reads as growing out of the
-- ground instead of standing on it like a dropped prop. These live here because
-- paint_deposit (which runs first on every respawn) resets the core to these numbers.
local CORE_SIZE = Vector3.new(1.15, 4.15, 1.15)
local CORE_LIFT = 2.0
local SWING_COOLDOWN = Configs.swingCooldown
local MINE_RANGE = Configs.mineRange
local RESPAWN_MIN = Configs.respawnMin
local RESPAWN_MAX = Configs.respawnMax
local SWING_R6 = 129967390
local SWING_R15 = 522635514
-- The Cinder Descent pass: three tiers, cards, tools, vehicles and authored hit feel.
local BUILD_VERSION = Configs.buildVersion

local store: any = nil
local rng = Random.new()

local storeAdapter = {
	get = function(key: string)
		if not store then
			error("DataStore unavailable")
		end
		return store:GetAsync(key)
	end,
	set = function(key: string, value: any)
		if not store then
			error("DataStore unavailable")
		end
		store:SetAsync(key, value)
	end,
}

local cutscene_for: (Player, State, string, Vector3?) -> ()

type State = {
	gems: number,
	pickaxe: number,
	discovered: { [string]: boolean },
	-- v55 personal guide, quest states and the repeatable echo counter.
	codex: { [string]: boolean },
	quests: { [string]: string },
	echoes: number,
	-- Session-only rhythm. A saved chain would let a relog bank a bonus.
	mineChain: number,
	lastStrikeAt: number,
	visited: { [string]: boolean },
	territory: string,
	-- The deep expedition is a separate landmark state; ``territory`` remains the Atlas
	-- territory used by the twelve-gem HUD and all Atlas rewards.
	zone: string,
	depthTier: number,
	equipped: string?,
	cardLevels: { [string]: number },
	fusion: { [string]: number },
	deck: { string },
	-- v58 diving progression and marine/Ignis codex. These are persisted, unlike the
	-- session-only oxygen meter.
	diveGear: number,
	marine: { [string]: boolean },
	ignis: { [string]: boolean },
	-- The chosen relationship, not the strongest combat gem. Bond points are earned
	-- only by the player who actually shattered the vein.
	muse: string?,
	museBond: { [string]: number },
	museSerial: number,
	finds: number,
	lastMine: number,
	lastNotice: number,
	lastAction: number,
	actionSerial: number,
	-- Session-only leader burst window. Cooldowns are not saved: a relog is not a way
	-- to bank a second active, and the card economy stays deterministic in the ledger.
	activeUntil: number,
	activeCooldown: number,
	dirty: boolean,
	loadSucceeded: boolean,
}

type CavePropPlacement = {
	key: string,
	position: Vector3,
	yaw: number,
}

type Deposit = {
	core: Part,
	light: PointLight,
	sparkles: ParticleEmitter,
	burst: ParticleEmitter,
	billboard: BillboardGui,
	barFill: Frame,
	barLabel: TextLabel,
	swing: Sound,
	impact: Sound,
	breakSound: Sound,
	active: boolean,
	hits: number,
	-- Swings landed by each player. The breaker is paid for their own contribution;
	-- Mica's demonstration hits and another player's swings never inflate it.
	playerHits: { [Player]: number },
	token: number,
	rarity: string,
	-- Which Atlas territory owns this vein and which material the HP bar names.
	territory: string,
	-- Cinder tier id (ember/grotto/core); nil on the surface, where the standard table runs.
	tier: string?,
	material: string,
	baseColor: Color3,
	-- The decorative shard cluster around the target core. Cosmetic only: the core
	-- stays the mining target, the hit-bar anchor and the glow light's parent.
	shards: { Part },
	-- v58 marine/Ignis seam metadata. The normal Atlas gem is still awarded for the
	-- existing collection; the codex records the exclusive formation name.
	abyssZone: string?,
	abyssGem: string?,
	abyssColor: { number }?,
	abyssKind: string?,
}

local pickaxe_template: Model? = nil
local pickaxe_templates: { [string]: Model } = {}

local function load_pickaxe_templates(): ()
	local keys = {
		stone = "PickaxeStarter",
		steel = "PickaxeSteel",
		titanium = "PickaxeTitanium",
		obsidian = "PickaxeObsidian",
		void = "PickaxeVoid",
	}
	for tierId, key in pairs(keys) do
		local spec = OriginalAssets.by_key(key)
		if spec and spec.assetId > 0 then
			local ok, template = pcall(function()
				return InsertService:LoadAsset(spec.assetId)
			end)
			if ok and template and template:IsA("Model") and template:FindFirstChildWhichIsA("BasePart", true) then
				pickaxe_templates[tierId] = template
			else
				warn(string.format("[server] pickaxe mesh %s (%d) did not load: %s", key, spec.assetId, tostring(template)))
			end
		end
	end
end

local states: { [Player]: State } = {}
local loading: { [Player]: boolean } = {}
local shopPrompts: { ProximityPrompt } = {}
local deposits: { Deposit } = {}

-- Filled by build_world as each territory is constructed. Travel reads only these
-- tables, so a failed secondary map leaves its gate unbuilt instead of teleporting
-- players into the void.
local territory_spawns: { [string]: Vector3 } = {}
local territory_floors: { [string]: number } = {}
local territory_hazards: { [string]: number } = {}
local territory_spawn_parts: { [string]: SpawnLocation } = {}
local deepBuild: any = nil
local abyssBuild: any = nil

-- ------------------------------------------------------------------- state
local function key_for(player: Player): string
	return "player_" .. tostring(player.UserId)
end

local function equipped_gem(state: State)
	if state.equipped then
		return Mining.by_id(state.equipped)
	end
	return nil
end

local function owned_cards(state: State): Cards.Owned
	return Cards.owned_from_discovered(state.discovered, state.cardLevels, state.fusion)
end

local function deck_bonus(state: State): Cards.Bonus
	return Cards.deck_bonus(state.deck, owned_cards(state))
end

local function active_profile(state: State): Cards.ActiveProfile?
	if os.clock() >= state.activeUntil then
		return nil
	end
	return Cards.active_profile(deck_bonus(state).active)
end

local function power_of(state: State): number
	local gem = equipped_gem(state)
	local profile = active_profile(state)
	return Mining.mining_power(1, state.pickaxe, if gem then gem.power else 1)
		* deck_bonus(state).attributes.miningPower
		* (if profile then profile.power else 1)
end

-- The server owns the walking-speed bonus too. It is written only when the deck
-- changes, never from a client attribute.
local function apply_card_speed(player: Player, state: State): ()
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.WalkSpeed = 22 * deck_bonus(state).attributes.staminaSpeedBonus
	end
end

local function load_state(player: Player): State
	local values = Persistence.load(key_for(player), storeAdapter, task.wait)
	if not values.loadSucceeded then
		warn(string.format("[server] not saving %s this session: the existing save could not be read", player.Name))
	end
	return {
		gems = values.gems,
		pickaxe = values.pickaxe,
		discovered = values.discovered,
		codex = values.codex,
		quests = values.quests,
		echoes = values.echoes,
		mineChain = 0,
		lastStrikeAt = 0,
		visited = values.visited,
		territory = "quarry",
		zone = "surface",
		depthTier = 0,
		equipped = values.equipped,
		cardLevels = values.cardLevels,
		fusion = values.fusion,
		deck = values.deck,
		diveGear = values.diveGear,
		marine = values.marine,
		ignis = values.ignis,
		muse = values.muse,
		museBond = values.museBond,
		museSerial = 0,
		finds = 0,
		lastMine = 0,
		lastNotice = 0,
		lastAction = 0,
		actionSerial = 0,
		activeUntil = 0,
		activeCooldown = 0,
		dirty = values.dirty,
		loadSucceeded = values.loadSucceeded,
	}
end

local function save_state(player: Player, state: State)
	local outcome = Persistence.save(key_for(player), state, storeAdapter)
	if outcome == "failed" then
		warn(string.format("[server] save failed for %s", player.Name))
	end
end

-- ------------------------------------------------------------------ player UI
-- One packed atlas attribute keeps the HUD from reading a half-updated table:
-- id|found|total|visited for every territory, in Atlas order.
local function atlas_data(state: State): string
	local rows: { string } = {}
	for _, territory in Atlas.list() do
		local gems = Mining.gems(territory.id)
		local found = 0
		for _, gem in gems do
			if state.discovered[gem.id] then
				found += 1
			end
		end
		table.insert(
			rows,
			string.format("%s|%d|%d|%d", territory.id, found, #gems, if state.visited[territory.id] then 1 else 0)
		)
	end
	return table.concat(rows, ";")
end

local function card_data(state: State): string
	local rows: { string } = {}
	for _, template in Cards.catalog() do
		if state.discovered[template.id] then
			local level = state.cardLevels[template.id] or 1
			local fusion = state.fusion[template.id] or 0
			table.insert(rows, string.format("%s|%d|%d", template.id, level, fusion))
		end
	end
	return table.concat(rows, ";")
end

local function publish(player: Player, state: State)
	local gem = equipped_gem(state)
	local power = power_of(state)
	local bonus = deck_bonus(state)

	local found: { string } = {}
	for _, candidate in Mining.gems(state.territory) do
		if state.discovered[candidate.id] then
			table.insert(found, candidate.id)
		end
	end
	local found_all = 0
	for _ in state.discovered do
		found_all += 1
	end
	local territory = Atlas.require(state.territory)
	local deep = state.zone == "cinder"
	local depthName = ""
	if deep then
		local tier = Deepworks.tiers()[math.clamp(state.depthTier, 1, #Deepworks.tiers())]
		if tier then
			depthName = tier.name
		end
	end

	player:SetAttribute("Gems", state.gems)
	player:SetAttribute("Pickaxe", state.pickaxe)
	player:SetAttribute("Power", power)
	player:SetAttribute("Territory", state.territory)
	player:SetAttribute("TerritoryName", territory.name)
	player:SetAttribute("Collection", #found)
	player:SetAttribute("CollectionTotal", #Mining.gems(state.territory))
	player:SetAttribute("CollectionAll", found_all)
	player:SetAttribute("CollectionAllTotal", Mining.collection_size())
	player:SetAttribute("Equipped", if gem then gem.name else "None")
	local muse = state.muse and Mining.by_id(state.muse) or nil
	player:SetAttribute("MuseId", if muse then muse.id else "")
	player:SetAttribute("MuseName", if muse then muse.name else "None")
	player:SetAttribute("MuseRank", if muse then Muses.rank(state.museBond[muse.id] or 0) else 0)
	player:SetAttribute("MuseData", Muses.encode(state.museBond))
	player:SetAttribute("CollectionIds", table.concat(found, ","))
	-- The HUD strip is territory-scoped, but the Muse album is global. Publishing a
	-- second list keeps the two views from silently sharing the wrong source.
	player:SetAttribute("AllCollectionIds", table.concat(Muses.album_ids(state.discovered), ","))
	player:SetAttribute("AtlasData", atlas_data(state))
	player:SetAttribute("PickaxeTier", ToolCatalog.pickaxe_tier(state.pickaxe).name)
	player:SetAttribute("Zone", state.zone)
	player:SetAttribute("ZoneName", if deep then "Cinder Descent" else territory.name)
	player:SetAttribute("DepthName", depthName)
	player:SetAttribute("DepthTier", state.depthTier)
	player:SetAttribute("DepthLevel", if deep then Deepworks.depth_level(Deepworks.tiers()[math.clamp(state.depthTier, 1, #Deepworks.tiers())].y) else 0)
	local ownedCount = 0
	for _ in owned_cards(state) do
		ownedCount += 1
	end
	player:SetAttribute("CardData", card_data(state))
	player:SetAttribute("DeckData", table.concat(state.deck, ","))
	player:SetAttribute("DeckBonus", bonus.attributes.miningPower)
	player:SetAttribute("DropBonus", bonus.attributes.dropMultiplier)
	player:SetAttribute("LuckBonus", bonus.attributes.luckBonus)
	player:SetAttribute("SpeedBonus", bonus.attributes.staminaSpeedBonus)
	player:SetAttribute("ActiveName", if bonus.active then bonus.active.name else "")
	player:SetAttribute("ActiveReady", os.clock() >= state.activeCooldown and bonus.active ~= nil)
	player:SetAttribute("ActiveUntil", state.activeUntil)
	player:SetAttribute("CardCount", ownedCount)
	local marineCount = 0
	for _ in state.marine do
		marineCount += 1
	end
	local ignisCount = 0
	for _ in state.ignis do
		ignisCount += 1
	end
	player:SetAttribute("MarineGemCount", marineCount)
	player:SetAttribute("IgnisGemCount", ignisCount)
	player:SetAttribute("DiveGear", state.diveGear)
	local marineRows: { string } = {}
	for name in state.marine do
		table.insert(marineRows, name)
	end
	table.sort(marineRows)
	player:SetAttribute("MarineGemData", table.concat(marineRows, ";"))
	apply_card_speed(player, state)
	player:SetAttribute("ToolsUnlocked", #ToolCatalog.unlocked(state.pickaxe))

	local stats = player:FindFirstChild("leaderstats")
	if stats then
		local gems = stats:FindFirstChild("Gems")
		if gems and gems:IsA("IntValue") then
			gems.Value = state.gems
		end
		local powerStat = stats:FindFirstChild("Power")
		if powerStat and powerStat:IsA("NumberValue") then
			powerStat.Value = power
		end
	end

	for _, prompt in shopPrompts do
		prompt.ObjectText = string.format("Pickaxe Lv %d — %d gems", state.pickaxe, Mining.pickaxe_cost(state.pickaxe))
	end
end

local function notify(player: Player, state: State, message: string)
	state.actionSerial += 1
	player:SetAttribute("LastActionEvent", string.format("%d|%s", state.actionSerial, message))
end

-- The daily spotlight Muse earns two bond points per vein. The ids come from the same
-- Atlas/Mining order the HUD uses, so the server and the client agree on the girl.
local function spotlight_id(): string
	local ids: { string } = {}
	for _, territory in Atlas.list() do
		for _, gem in Mining.gems(territory.id) do
			table.insert(ids, gem.id)
		end
	end
	return MuseSpotlight.for_day(MuseSpotlight.day_number(os.time()), ids)
end

-- One bond point per shattered vein with the selected Muse, or two for the spotlight
-- Muse. The helper returns a packed rank-up event only when the rank actually changes,
-- so the client can celebrate without replaying the whole album on every join.
local function add_muse_bond(state: State): string?
	local id = state.muse
	if not id then
		return nil
	end
	local muse = Muses.by_id(id)
	if not muse then
		return nil
	end
	local before = state.museBond[id] or 0
	local after = Muses.add(before, 1)
	if id == spotlight_id() then
		after = Muses.add(after, 1)
	end
	if after == before then
		return nil
	end
	state.museBond[id] = after
	state.dirty = true
	local oldRank = Muses.rank(before)
	local newRank = Muses.rank(after)
	if newRank <= oldRank then
		return nil
	end
	state.museSerial += 1
	return string.format("%d|%s|%d|%d", state.museSerial, id, newRank, after)
end

local function announce(player: Player, state: State, message: string, gemId: string?, first: boolean?)
	state.finds += 1
	-- One packed attribute, so the card never reads a gem id from before this event.
	local event = string.format(
		"%d|%s|%s|%s",
		state.finds,
		gemId or "",
		if first == true then "1" else "0",
		message
	)
	player:SetAttribute("LastFindEvent", event)
end

-- The only client-to-server gateway. Deck and card upgrades are validated against the
-- server-owned discovered map; the client can only choose among cards it already owns.
local actionRemote = ReplicatedStorage:FindFirstChild("HiddenGemsAction")
if not actionRemote then
	actionRemote = Instance.new("RemoteEvent")
	actionRemote.Name = "HiddenGemsAction"
	actionRemote.Parent = ReplicatedStorage
end

local function handle_action(player: Player, action: string, payload: any): ()
	local state = states[player]
	if not state or os.clock() - state.lastAction < 0.25 then
		return
	end
	state.lastAction = os.clock()
	if action == "QuickVehicle" then
		if not VehicleBay.quick_summon(player) then
			notify(player, state, "Stand near a garage or dock to summon a machine")
		end
	elseif action == "SummonCompanion" then
		if player:GetAttribute("CompanionActive") == true then
			CompanionMiners.dismiss(player)
			return
		end
		if #state.deck == 0 then
			notify(player, state, "Equip a leader in the card deck first")
			return
		end
		if not CompanionMiners.summon(player) then
			notify(player, state, "The party leader is not available")
		end
	elseif action == "SummonMuse" then
		if player:GetAttribute("MuseActive") == true then
			MuseSummon.dismiss(player)
			return
		end
		if not MuseSummon.summon(player) then
			notify(player, state, "The Muse is not ready yet (bond rank 1, 5 s cooldown)")
		end
	elseif action == "SetDeck" then
		if type(payload) ~= "table" then
			return
		end
		-- Reject an oversized party instead of silently keeping its first three cards:
		-- a truncated deck is a different request from the one the client sent.
		if #payload > Cards.max_deck() then
			notify(player, state, string.format("A party can hold only %d cards", Cards.max_deck()))
			return
		end
		local deck: { string } = {}
		for _, id in payload do
			if type(id) == "string" then
				table.insert(deck, id)
			end
		end
		local valid, reason = Cards.validate_deck(deck, owned_cards(state))
		if not valid then
			notify(player, state, reason)
			return
		end
		state.deck = deck
		state.dirty = true
		publish(player, state)
		notify(player, state, if #deck == 0 then "Party cleared" else "Party updated")
	elseif action == "SetMuse" then
		if type(payload) ~= "string" then
			return
		end
		if not state.discovered[payload] or not Mining.by_id(payload) then
			notify(player, state, "That Muse has not been discovered yet")
			return
		end
		if not Persistence.set_muse(state, payload) then
			notify(player, state, "She is already your Muse")
			return
		end
		publish(player, state)
		notify(player, state, string.format("Muse bond: %s", Muses.require(payload).name))
	elseif action == "UseActive" then
		local bonus = deck_bonus(state)
		local profile = Cards.active_profile(bonus.active)
		if not bonus.active or not profile then
			notify(player, state, "The party leader has no active ability")
			return
		end
		if os.clock() < state.activeCooldown then
			notify(player, state, string.format("%s is cooling down (%.1fs)", profile.label, state.activeCooldown - os.clock()))
			return
		end
		state.activeUntil = os.clock() + profile.duration
		state.activeCooldown = os.clock() + bonus.active.cooldown
		publish(player, state)
		notify(player, state, string.format("%s active for %.0fs", profile.label, profile.duration))
		-- The window ending is a real stat change: publish it so Power, DropBonus and the
		-- card button do not show the burst until the next swing.
		task.delay(profile.duration, function()
			if states[player] == state and os.clock() >= state.activeUntil then
				publish(player, state)
			end
		end)
		-- A quiet player should still see the button come back when the cooldown ends;
		-- waiting for the next vein break would leave the UI stale.
		task.delay(bonus.active.cooldown, function()
			if states[player] == state and os.clock() >= state.activeCooldown then
				player:SetAttribute("ActiveReady", true)
			end
		end)
	elseif action == "UpgradeCard" then
		if type(payload) ~= "string" then
			return
		end
		local owned = owned_cards(state)[payload]
		if not owned then
			notify(player, state, "That card is not in your collection")
			return
		end
		local allowed, reason = Cards.can_upgrade(owned, state.gems)
		if not allowed then
			notify(player, state, reason)
			return
		end
		local cost = Cards.upgrade_cost(owned.level)
		state.gems -= cost
		state.cardLevels[payload] = owned.level + 1
		state.dirty = true
		publish(player, state)
		notify(player, state, string.format("%s reached card level %d", Cards.require(payload).name, owned.level + 1))
	elseif action == "FuseCard" then
		if type(payload) ~= "string" then
			return
		end
		local owned = owned_cards(state)[payload]
		if not owned then
			notify(player, state, "That card is not in your collection")
			return
		end
		local allowed, reason = Cards.can_fuse(owned, state.gems)
		if not allowed then
			notify(player, state, reason)
			return
		end
		local cost = Cards.fuse_cost(owned.level, owned.fusion)
		state.gems -= cost
		state.fusion[payload] = owned.fusion + 1
		state.dirty = true
		publish(player, state)
		notify(player, state, string.format("%s fused to %s", Cards.require(payload).name, Cards.fusion_label(owned.fusion + 1)))
	end
end

-- A headless or edit-mode build loads Boot without a running server, and OnServerEvent
-- is server-only. Connect it only when a game actually runs.
if RunService:IsRunning() then
	actionRemote.OnServerEvent:Connect(handle_action)
end

-- ------------------------------------------------------------------- deposits
local function set_vein_bar(deposit: Deposit): ()
	local ratio = math.clamp(deposit.hits / DEPOSIT_HITS, 0, 1)
	deposit.barFill.Size = UDim2.fromScale(ratio, 1)
	deposit.barFill.BackgroundColor3 = deposit.baseColor
	deposit.barLabel.Text = string.format("%s vein  %d/%d", deposit.abyssGem or deposit.material, deposit.hits, DEPOSIT_HITS)
end

local function paint_deposit(deposit: Deposit, rarity: string)
	local gem = Mining.gem(rarity, deposit.territory)
	local color = Color3.fromRGB(gem.color[1], gem.color[2], gem.color[3])

	deposit.rarity = rarity
	deposit.material = Atlas.material(deposit.territory, rarity)
	deposit.baseColor = color
	deposit.core.Color = color
	deposit.core.Material = Enum.Material.Glass
	deposit.core.Size = CORE_SIZE
	deposit.core.Transparency = 0
	-- The shards take the vein colour with a little white in the tips, so a Legendary
	-- seam reads different from a Common one from across the quarry.
	for index, shard in deposit.shards do
		shard.Color = color:Lerp(Color3.new(1, 1, 1), 0.16 + (index % 3) * 0.08)
		shard.Material = Enum.Material.Glass
		shard.Transparency = 0.1 + (index % 4) * 0.05
	end
	deposit.core:SetAttribute("VeinActive", true)
	deposit.core:SetAttribute("Mineable", true)
	deposit.core:SetAttribute("HitsRemaining", DEPOSIT_HITS)
	deposit.core:SetAttribute("MaxHits", DEPOSIT_HITS)
	deposit.core:SetAttribute("TerritoryId", deposit.territory)
	deposit.core:SetAttribute("MaterialName", deposit.material)
	deposit.billboard.Enabled = true
	deposit.light.Color = color
	deposit.light.Enabled = true
	deposit.sparkles.Color = ColorSequence.new(color)
	deposit.sparkles.Enabled = true
	deposit.burst.Color = ColorSequence.new(color)
	deposit.active = true
	deposit.hits = DEPOSIT_HITS
	deposit.core.Parent:SetAttribute("TerritoryId", deposit.territory)
	table.clear(deposit.playerHits)
	set_vein_bar(deposit)
end

local function roll_deposit_rarity(deposit: Deposit): string
	if deposit.tier then
		return Mining.roll_deep_rarity(rng:NextNumber(), deposit.tier)
	end
	return Mining.roll_rarity(rng:NextNumber())
end

	local function reseed(deposit: Deposit): ()
	if deposit.abyssGem and deposit.abyssColor then
		deposit.core.Color = Color3.fromRGB(deposit.abyssColor[1], deposit.abyssColor[2], deposit.abyssColor[3])
		deposit.baseColor = deposit.core.Color
	end
end

local function respawn(deposit: Deposit)
	paint_deposit(deposit, roll_deposit_rarity(deposit))
	reseed(deposit)
	set_vein_bar(deposit)
end

local function hit_sparks(deposit: Deposit): ()
	deposit.burst:Emit(20)
	local flash = Instance.new("PointLight")
	flash.Name = "HitFlash"
	flash.Range = 20
	flash.Brightness = 3.4
	flash.Color = deposit.baseColor:Lerp(Color3.new(1, 1, 1), 0.35)
	flash.Parent = deposit.core
	TweenService:Create(flash, TweenInfo.new(0.22, Enum.EasingStyle.Quad), { Brightness = 0 }):Play()
	Debris:AddItem(flash, 0.24)
	local label = Instance.new("BillboardGui")
	label.Name = "HitFloat"
	label.Size = UDim2.fromOffset(72, 26)
	label.StudsOffset = Vector3.new(0, 3.4, 0)
	label.AlwaysOnTop = true
	label.MaxDistance = 44
	label.Parent = deposit.core

	local text = Instance.new("TextLabel")
	text.BackgroundTransparency = 1
	text.Size = UDim2.fromScale(1, 1)
	text.Font = Enum.Font.GothamBold
	text.Text = "CRACK"
	text.TextColor3 = deposit.baseColor:Lerp(Color3.new(1, 1, 1), 0.45)
	text.TextSize = 16
	text.TextStrokeTransparency = 0.25
	text.Parent = label

	TweenService:Create(
		label,
		TweenInfo.new(0.5, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
		{ StudsOffset = Vector3.new(0, 4.6, 0) }
	):Play()
	TweenService:Create(
		text,
		TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
		{ TextTransparency = 1, TextStrokeTransparency = 1 }
	):Play()
	Debris:AddItem(label, 0.58)
end

local function break_wave(deposit: Deposit): ()
	deposit.burst:Emit(36)
	local ring = Instance.new("Part")
	ring.Name = "BreakWave"
	ring.Shape = Enum.PartType.Ball
	ring.Size = Vector3.new(1, 1, 1)
	ring.CFrame = CFrame.new(deposit.core.Position)
	ring.Color = deposit.baseColor
	ring.Material = Enum.Material.Neon
	ring.Transparency = 0.15
	ring.Anchored = true
	ring.CanCollide = false
	ring.CanQuery = false
	ring.CanTouch = false
	ring.Parent = deposit.core.Parent
	TweenService:Create(
		ring,
		TweenInfo.new(0.38, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
		{ Size = Vector3.new(9, 9, 9), Transparency = 1 }
	):Play()
	Debris:AddItem(ring, 0.42)
end

local function deplete(deposit: Deposit)
	deposit.active = false
	deposit.breakSound:Play()
	deposit.token += 1
	local token = deposit.token
	deposit.billboard.Enabled = false
	deposit.light.Enabled = false
	deposit.sparkles.Enabled = false
	deposit.core:SetAttribute("VeinActive", false)
	deposit.core:SetAttribute("Mineable", false)
	deposit.core:SetAttribute("HitsRemaining", 0)
	TweenService:Create(
		deposit.core,
		TweenInfo.new(0.2, Enum.EasingStyle.Quad, Enum.EasingDirection.In),
		{ Size = Vector3.new(0.35, 0.8, 0.35), Transparency = 0.95 }
	):Play()
	break_wave(deposit)
	task.delay(RESPAWN_MIN + rng:NextNumber() * (RESPAWN_MAX - RESPAWN_MIN), function()
		if deposit.token == token then
			respawn(deposit)
		end
	end)
end

local function flash(deposit: Deposit)
	deposit.core.Color = Color3.new(1, 1, 1)
	local baseSize = deposit.core.Size
	deposit.core.Size = baseSize * 1.08
	TweenService:Create(
		deposit.core,
		TweenInfo.new(0.1, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
		{ Size = baseSize }
	):Play()
	task.delay(0.08, function()
		if deposit.active then
			deposit.core.Color = deposit.baseColor
		end
	end)
end

local function damage_vein(deposit: Deposit, player: Player?, power: number?): boolean
	if not deposit.active then
		return false
	end
	deposit.hits -= 1
	deposit.core:SetAttribute("HitsRemaining", math.max(0, deposit.hits))
	set_vein_bar(deposit)
	deposit.swing:Play()
	deposit.impact.PlaybackSpeed = Juice.pitch(deposit.token * 7 + deposit.hits * 3)
	deposit.impact:Play()
	if player then
		local state = states[player]
		if state then
			local now = os.clock()
			state.mineChain = Mining.chain_step(state.mineChain, now - state.lastStrikeAt)
			state.lastStrikeAt = now
			player:SetAttribute("MineChain", state.mineChain)
			state.actionSerial += 1
			local effectivePower = (power or 1) * Mining.chain_bonus(state.mineChain)
			local shake = Juice.shake(effectivePower, deposit.rarity)
			player:SetAttribute(
				"LastHitEvent",
				string.format(
					"%d|%.2f|%s|%s|%.1f|%.1f|%.1f|%.2f",
					state.actionSerial,
					effectivePower,
					deposit.material,
					deposit.rarity,
					deposit.core.Position.X,
					deposit.core.Position.Y,
					deposit.core.Position.Z,
					shake.amplitude
				)
			)
		end
	end
	if deposit.hits <= 0 then
		deplete(deposit)
		return true
	end
	flash(deposit)
	hit_sparks(deposit)
	return false
end

local function award_deposit(player: Player, deposit: Deposit)
	local state = states[player]
	if not state then
		return
	end
	local bonus = deck_bonus(state)
	local profile = active_profile(state)
	local baseGem = Mining.gem(deposit.rarity, deposit.territory)
	local gem = baseGem
	local upgraded = false
	-- Luck raises the rare-vein roll. It can promote one step, never past Legendary,
	-- and the promoted gem is the one actually discovered and paid.
	local luck = bonus.attributes.luckBonus * (if profile then profile.luckBonus else 1)
	local chance = math.clamp((luck - 1) * 1.5, 0, 0.5)
	if rng:NextNumber() < chance then
		local nextRarity = Mining.next_rarity(baseGem.rarity)
		if nextRarity then
			gem = Mining.gem(nextRarity, deposit.territory)
			upgraded = true
		end
	end
	local codexAdded = false
	if deposit.abyssGem then
		local bucket = if deposit.abyssKind == "ignis" then state.ignis else state.marine
		if not bucket[deposit.abyssGem] then
			bucket[deposit.abyssGem] = true
			codexAdded = true
			state.dirty = true
		end
	end
	local first = not state.discovered[gem.id]
	if first then
		state.discovered[gem.id] = true
		Persistence.equip_best(state)
		-- The first Muse is a welcoming default, not a permanent choice. The player can
		-- switch at any time from a discovered portrait card or the gallery.
		if not state.muse then
			state.muse = gem.id
		end
		local present = false
		for _, cardId in state.deck do
			if cardId == gem.id then
				present = true
			end
		end
		if not present and #state.deck < Cards.max_deck() then
			table.insert(state.deck, gem.id)
		end
		if gem.rarity == "Legendary" then
			cutscene_for(player, state, "LegendaryFind", deposit.core.Position)
		end
	end

	local drop = bonus.attributes.dropMultiplier * (if profile then profile.dropMultiplier else 1)
	local chain = math.max(1, state.mineChain)
	local award = math.max(
		1,
		math.floor(
			Mining.vein_reward(gem, power_of(state), math.max(1, deposit.playerHits[player] or 1))
				* drop
				* Mining.chain_bonus(chain)
				+ 0.5
		)
	)
	state.gems += award
	state.dirty = true
	local museEvent = add_muse_bond(state)
	publish(player, state)
	-- Where this find happened, so the client can put its spotlight on the seam that
	-- broke instead of guessing from the player's own position.
	player:SetAttribute(
		"LastFindSpot",
		string.format("%.1f|%.1f|%.1f", deposit.core.Position.X, deposit.core.Position.Y, deposit.core.Position.Z)
	)
	if museEvent then
		player:SetAttribute("MuseEvent", museEvent)
	end

	local message = string.format("%s vein shattered! +%d gems · %s", deposit.abyssGem or deposit.material, award, gem.name)
	if codexAdded and deposit.abyssGem then
		message ..= " · new codex: " .. deposit.abyssGem
	end
	if upgraded then
		message ..= " · luck!"
	end
	if chain >= 3 then
		message ..= string.format(" · resonance x%d", chain)
	end
	if first then
		message = string.format("First discovery: %s! +%d gems", gem.name, award)
	end
	state.mineChain = 0
	task.delay(0.8, function()
		-- Only clear the replicated meter if the next swing has not already started a new
		-- chain. Otherwise a fast second vein would hide a live chain on the HUD.
		if states[player] == state and state.mineChain == 0 then
			player:SetAttribute("MineChain", 0)
		end
	end)
	announce(player, state, message, gem.id, first)
end

local function mine_deposit(player: Player, deposit: Deposit, cooldown: number?)
	local state = states[player]
	if not state or not deposit.active then
		return
	end
	local wait = cooldown or SWING_COOLDOWN
	if os.clock() - state.lastMine < wait then
		return
	end
	state.lastMine = os.clock()

	local broken = damage_vein(deposit, player, power_of(state))
	deposit.playerHits[player] = (deposit.playerHits[player] or 0) + 1
	if not broken then
		local rhythm = if state.mineChain >= 3 then string.format(" · resonance x%d", state.mineChain) else ""
		notify(
			player,
			state,
			string.format("%s vein: %d swing%s to break%s", deposit.material, deposit.hits, if deposit.hits == 1 then "" else "s", rhythm)
		)
		return
	end

	award_deposit(player, deposit)
end

local function line_of_sight(character: Model, deposit: Deposit): boolean
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	-- Exclude the whole CrystalVein model, including the new host outcrops and base,
	-- so those rocks cannot block the ray to the core. Never exclude the vein's parent:
	-- that parent can be the whole CinderDescent map, which would let players mine walls.
	local filter: { Instance } = { character, deposit.core }
	local owner = deposit.core.Parent
	if owner and owner:IsA("Model") and owner.Name == "CrystalVein" then
		for _, item in owner:GetDescendants() do
			if item:IsA("BasePart") then
				table.insert(filter, item)
			end
		end
	end
	params.FilterDescendantsInstances = filter
	local root = character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return false
	end
	local result = workspace:Raycast(root.Position, deposit.core.Position - root.Position, params)
	return result == nil
end

local function try_mine(player: Player, cooldown: number?)
	local state = states[player]
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not state or not character or not root or not root:IsA("BasePart") then
		return
	end

	local nearest: Deposit? = nil
	local best = MINE_RANGE
	for _, deposit in deposits do
		if deposit.active then
			local offset = deposit.core.Position - root.Position
			local flat = Vector3.new(offset.X, 0, offset.Z)
			local distance = flat.Magnitude
			if distance <= best then
				local facing = Vector3.new(root.CFrame.LookVector.X, 0, root.CFrame.LookVector.Z)
				if distance < 0.01 or facing:Dot(flat.Unit) > -0.25 then
					nearest = deposit
					best = distance
				end
			end
		end
	end

	if not nearest then
		if os.clock() - state.lastNotice > 1.2 then
			state.lastNotice = os.clock()
			notify(player, state, "Move closer to a glowing vein and click")
		end
		return
	end
	if not line_of_sight(character, nearest) then
		if os.clock() - state.lastNotice > 1.2 then
			state.lastNotice = os.clock()
			notify(player, state, "A wall is blocking that vein")
		end
		return
	end
	mine_deposit(player, nearest, cooldown)
end

local make_part: (Vector3, Vector3, Color3, Enum.Material, Instance) -> Part

local function find_nearest_deposit(player: Player, range: number, rareOnly: boolean?): Deposit?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return nil
	end
	local nearest: Deposit? = nil
	local best = range
	for _, deposit in deposits do
		if deposit.active then
			local distance = (deposit.core.Position - root.Position).Magnitude
			local rareEnough = not rareOnly or ToolCatalog.rarity_value(deposit.rarity) >= ToolCatalog.rarity_value(ToolCatalog.scanner_min_rarity())
			if distance <= best and rareEnough then
				nearest = deposit
				best = distance
			end
		end
	end
	return nearest
end

local function scanner_pulse(player: Player)
	local state = states[player]
	if not state then
		return
	end
	local found = find_nearest_deposit(player, 58, true)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not found or not root or not root:IsA("BasePart") then
		notify(player, state, "Scanner: no rare seam in range — move deeper")
		return
	end
	local highlight = Instance.new("Highlight")
	highlight.Name = "ScannerPulse"
	highlight.Adornee = found.core
	highlight.FillColor = found.baseColor
	highlight.FillTransparency = 0.68
	highlight.OutlineColor = Color3.fromRGB(255, 246, 198)
	highlight.DepthMode = Enum.HighlightDepthMode.AlwaysOnTop
	highlight.Parent = found.core
	Debris:AddItem(highlight, 4)
	local distance = (found.core.Position - root.Position).Magnitude
	player:SetAttribute("ScannerResult", string.format("%s|%.1f", found.material, distance))
	notify(player, state, string.format("Scanner: %s seam · %.0f studs", found.material, distance))
end

local function blast_deposits(player: Player)
	local state = states[player]
	if not state then
		return
	end
	local target = find_nearest_deposit(player, 20, false)
	if not target then
		notify(player, state, "Blasting charge: no seam in range")
		return
	end
	local charge = make_part(
		Vector3.new(0.9, 0.9, 0.9),
		target.core.Position,
		Color3.fromRGB(220, 62, 42),
		Enum.Material.Neon,
		target.core.Parent
	)
	charge.Name = "BlastingCharge"
	charge.Anchored = true
	charge.CanCollide = false
	local light = Instance.new("PointLight")
	light.Range = 12
	light.Brightness = 2
	light.Color = Color3.fromRGB(255, 96, 48)
	light.Parent = charge
	notify(player, state, "Charge planted — clear the seam")
	task.delay(ToolCatalog.charge_fuse(), function()
		if not charge.Parent or not target.core.Parent then
			if charge.Parent then
				charge:Destroy()
			end
			return
		end
		for _, deposit in deposits do
			if deposit.active and (deposit.core.Position - charge.Position).Magnitude <= ToolCatalog.require("charge").areaOfEffect then
				for _ = 1, DEPOSIT_HITS do
					if deposit.active then
						damage_vein(deposit, player, power_of(state))
					end
				end
				deposit.playerHits[player] = math.max(deposit.playerHits[player] or 0, DEPOSIT_HITS)
				if not deposit.active then
					award_deposit(player, deposit)
				end
			end
		end
		charge:Destroy()
	end)
end

local function grapple_to_anchor(player: Player)
	local state = states[player]
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not state or not root or not root:IsA("BasePart") then
		return
	end
	local best: BasePart? = nil
	local bestDistance = ToolCatalog.require("grapple").areaOfEffect
	-- CinderCore already returned every anchor it built; scanning all of Workspace on each
	-- click is unnecessary work and would pick up a future decorative attribute too.
	if deepBuild then
		for _, item in deepBuild.anchors do
			local distance = (item.Position - root.Position).Magnitude
			if distance < bestDistance then
				best = item
				bestDistance = distance
			end
		end
	end
	if not best then
		notify(player, state, "Grapple: no anchor in range")
		return
	end
	local direction = (best.Position - root.Position).Unit
	root.AssemblyLinearVelocity = direction * ToolCatalog.grapple_boost() + Vector3.new(0, 26, 0)
	local beamPart = make_part(Vector3.new(0.12, 0.12, 0.12), root.Position, Color3.fromRGB(255, 214, 110), Enum.Material.Neon, workspace)
	beamPart.Name = "GrappleLine"
	beamPart.CanCollide = false
	local a0 = Instance.new("Attachment")
	a0.Parent = beamPart
	local a1 = Instance.new("Attachment")
	a1.Parent = best
	local beam = Instance.new("Beam")
	beam.Attachment0 = a0
	beam.Attachment1 = a1
	beam.Color = ColorSequence.new(Color3.fromRGB(255, 214, 110))
	beam.Width0 = 0.18
	beam.Width1 = 0.18
	beam.LightEmission = 1
	beam.Parent = beamPart
	Debris:AddItem(beamPart, 0.65)
	notify(player, state, "Grapple line away")
end

local function launch_flare(player: Player)
	local state = states[player]
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not state or not root or not root:IsA("BasePart") then
		return
	end
	local flare = make_part(Vector3.new(0.5, 0.5, 0.5), root.Position + root.CFrame.LookVector * 3 + Vector3.new(0, 2, 0), Color3.fromRGB(255, 96, 52), Enum.Material.Neon, workspace)
	flare.Name = "Flare"
	flare.CanCollide = false
	flare.Anchored = false
	flare.AssemblyLinearVelocity = root.CFrame.LookVector * 45 + Vector3.new(0, 20, 0)
	local light = Instance.new("PointLight")
	light.Range = 28
	light.Brightness = 3
	light.Color = Color3.fromRGB(255, 112, 52)
	light.Parent = flare
	local trail = Instance.new("ParticleEmitter")
	trail.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	trail.Rate = 18
	trail.Lifetime = NumberRange.new(0.2, 0.6)
	trail.Speed = NumberRange.new(0.1, 0.8)
	trail.Size = NumberSequence.new(0.25)
	trail.LightEmission = 1
	trail.Color = ColorSequence.new(Color3.fromRGB(255, 120, 64))
	trail.Parent = flare
	Debris:AddItem(flare, 9)
	notify(player, state, "Flare away — watch the gallery")
end

local function start_drill(player: Player, tool: Tool)
	-- A restarted Activated must never leave a second task boring the same seam. The
	-- serial identifies this run; a newer run invalidates the old loop. A cooling lock
	-- also stops a player from resetting DrillHeat to zero and skipping the overheat cost.
	if tool:GetAttribute("DrillRunning") == true or tool:GetAttribute("DrillCooling") == true then
		return
	end
	local serial = (tonumber(tool:GetAttribute("DrillSerial")) or 0) + 1
	tool:SetAttribute("DrillSerial", serial)
	tool:SetAttribute("DrillRunning", true)
	tool:SetAttribute("DrillCooling", false)
	tool:SetAttribute("DrillHeat", 0)
	task.spawn(function()
		local heat = 0
		while tool.Parent and player.Character and tool.Parent == player.Character
			and tool:GetAttribute("DrillSerial") == serial
			and tool:GetAttribute("DrillRunning") == true do
			if heat >= ToolCatalog.drill_heat_cap() then
				local state = states[player]
				if state then
					notify(player, state, "Drill overheated — release to cool")
				end
				break
			end
			try_mine(player, ToolCatalog.drill_interval())
			heat = math.min(ToolCatalog.drill_heat_cap(), heat + ToolCatalog.drill_heat_per_tick())
			tool:SetAttribute("DrillHeat", heat)
			task.wait(ToolCatalog.drill_interval())
		end
		if not tool.Parent or tool:GetAttribute("DrillSerial") ~= serial then
			return
		end
		tool:SetAttribute("DrillRunning", false)
		tool:SetAttribute("DrillCooling", true)
		while tool.Parent and tool:GetAttribute("DrillSerial") == serial and heat > 0 do
			heat = math.max(0, heat - ToolCatalog.drill_cool_per_tick())
			tool:SetAttribute("DrillHeat", heat)
			task.wait(0.18)
		end
		if tool.Parent and tool:GetAttribute("DrillSerial") == serial then
			tool:SetAttribute("DrillCooling", false)
		end
	end)
end

local utilityLast: { [Player]: { [string]: number } } = {}

local function utility_ready(player: Player, id: string): boolean
	local now = os.clock()
	local byTool = utilityLast[player]
	if not byTool then
		byTool = {}
		utilityLast[player] = byTool
	end
	if now - (byTool[id] or 0) < ToolCatalog.cooldown(id) then
		return false
	end
	byTool[id] = now
	return true
end

local function bind_utility_tool(player: Player, tool: Tool)
	AssetForgeRuntime.tag_tool(tool)
	local id = tool:GetAttribute("ToolId")
	tool.Activated:Connect(function()
		if type(id) ~= "string" or not utility_ready(player, id) then
			return
		end
		if id == "drill" then
			start_drill(player, tool)
		elseif id == "scanner" then
			scanner_pulse(player)
		elseif id == "charge" then
			blast_deposits(player)
		elseif id == "grapple" then
			grapple_to_anchor(player)
		elseif id == "flare" then
			launch_flare(player)
		end
	end)
	tool.Deactivated:Connect(function()
		if id == "drill" then
			tool:SetAttribute("DrillRunning", false)
		end
	end)
	if id == "lantern" then
		local light: PointLight? = nil
		tool.Equipped:Connect(function()
			local character = player.Character
			local root = character and character:FindFirstChild("HumanoidRootPart")
			if root and root:IsA("BasePart") then
				light = Instance.new("PointLight")
				light.Name = "CandelaLanternLight"
				light.Range = 32
				light.Brightness = 2.4
				light.Color = Color3.fromRGB(255, 198, 112)
				light.Shadows = true
				light.Parent = root
			end
		end)
		tool.Unequipped:Connect(function()
			if light then
				light:Destroy()
				light = nil
			end
		end)
	end
end

local function sync_tools(player: Player, state: State): { string }
	local backpack = player:FindFirstChildOfClass("Backpack")
	if not backpack then
		return {}
	end
	local added: { string } = {}
	for _, spec in ToolCatalog.unlocked(state.pickaxe) do
		local existing = backpack:FindFirstChild(spec.name) or (player.Character and player.Character:FindFirstChild(spec.name))
		if not existing then
			local tool = ToolFactory.create(spec.id)
			if tool then
				tool.Parent = backpack
				bind_utility_tool(player, tool)
				table.insert(added, spec.name)
			end
		end
	end
	return added
end

-- ---------------------------------------------------------------- miner NPC
-- Mica is an original, script-built miner. She is deliberately server-owned so every
-- player sees the same walk and vein strikes. She chips a vein only down to 2 HP; the
-- player still lands the last two cracks and owns the break payout.
local function npc_strike(deposit: Deposit): boolean
	if not deposit.active or deposit.hits <= 2 then
		-- Leave the last two cracks for the player: Mica demonstrates the swing
		-- without turning a node into a one-click reward.
		return false
	end
	local gem = Mining.gem(deposit.rarity, deposit.territory)
	damage_vein(deposit)
	print(string.format("[Mica] strikes the %s vein (%d hits left)", gem.name, deposit.hits))
	return true
end

local function npc_strike_at(position: Vector3): boolean
	-- The crew's strike is decorative, not a player reward. It still uses the real
	-- vein state and hit count so the visible mining loop is honest.
	local nearest: Deposit? = nil
	local best = 9
	for _, deposit in deposits do
		if deposit.active then
			local dx = position.X - deposit.core.Position.X
			local dz = position.Z - deposit.core.Position.Z
			local gap = math.sqrt(dx * dx + dz * dz)
			if gap <= best then
				nearest = deposit
				best = gap
			end
		end
	end
	if nearest then
		return npc_strike(nearest)
	end
	return false
end

function make_part(size: Vector3, position: Vector3, color: Color3, material: Enum.Material, parent: Instance): Part
	local part = Instance.new("Part")
	part.Size = size
	part.Position = position
	part.Color = color
	part.Material = material
	part.Anchored = true
	part.TopSurface = Enum.SurfaceType.Smooth
	part.BottomSurface = Enum.SurfaceType.Smooth
	part.Parent = parent
	return part
end

-- Decorative CC0 props. They are intentionally non-collidable and have no prompts: the
-- mineable veins remain the only interactable objects in the cave.
local CAVE_PROP_LAYOUT: { CavePropPlacement } = {
	{ key = "StoneLarge", position = Vector3.new(-13, 0, -35), yaw = 0.3 },
	{ key = "StoneLarge", position = Vector3.new(13, 0, -36), yaw = -0.6 },
	{ key = "StoneLarge", position = Vector3.new(-26, 0, -17), yaw = 1.1 },
	{ key = "StoneLarge", position = Vector3.new(27, 0, -14), yaw = -0.2 },
	{ key = "StoneSmall", position = Vector3.new(9, 0, -32), yaw = 0.8 },
	{ key = "StoneSmall", position = Vector3.new(-20, 0, -30), yaw = -1.3 },
	{ key = "IronNugget", position = Vector3.new(-8, 0, -34), yaw = 0.4 },
	{ key = "CopperNugget", position = Vector3.new(8, 0, -28), yaw = -0.7 },
	{ key = "GoldNugget", position = Vector3.new(11, 0, -22), yaw = 1.2 },
}

local function build_cave_props(parent: Instance): Folder
	local folder = Instance.new("Folder")
	folder.Name = "CaveProps"
	folder.Parent = parent

	-- Load each unique model once, then clone it for every placement. LoadAsset is a
	-- server-only API and the assets belong to the experience owner.
	local templates: { [string]: Model } = {}
	for _, spec in PropAssets.specs do
		local ok, loaded = pcall(function()
			return InsertService:LoadAsset(spec.assetId)
		end)
		if ok and loaded and loaded:IsA("Model") and loaded:FindFirstChildWhichIsA("BasePart", true) then
			templates[spec.key] = loaded
		else
			warn(string.format("[server] cave prop %s (%d) did not load: %s", spec.displayName, spec.assetId, tostring(loaded)))
		end
	end

	for index, placement in CAVE_PROP_LAYOUT do
		local spec = PropAssets.by_id(placement.key)
		local template = spec and templates[spec.key]
		if spec and template then
			local model = template:Clone()
			model.Name = string.format("CaveProp_%s_%02d", spec.key, index)
			model:SetAttribute("KayKitAssetId", spec.assetId)
			model:SetAttribute("Licence", "CC0-1.0")

			for _, item in model:GetDescendants() do
				if item:IsA("BasePart") then
					item.Anchored = true
					item.CanCollide = false
					item.CanQuery = false
					item.CanTouch = false
				elseif item:IsA("ProximityPrompt") then
					item:Destroy()
				end
			end

			local primary = model.PrimaryPart or model:FindFirstChildWhichIsA("BasePart", true)
			if primary then
				model.PrimaryPart = primary
			end

			local extent = model:GetExtentsSize()
			local longest = math.max(extent.X, extent.Y, extent.Z)
			if longest > 0 then
				local scaled = pcall(function()
					model:ScaleTo(spec.targetSize / longest)
				end)
				if not scaled then
					warn("[server] cave prop " .. model.Name .. " could not scale")
				end
			end

			model:PivotTo(CFrame.new(placement.position) * CFrame.Angles(0, placement.yaw, 0))
			local bounds, boundsSize = model:GetBoundingBox()
			local bottom = bounds.Y - boundsSize.Y / 2
			model:PivotTo(bounds + Vector3.new(0, placement.position.Y - bottom, 0))
			model.Parent = folder
		elseif not spec then
			warn(string.format("[server] cave prop layout key %q is not registered", placement.key))
		end
	end

	for _, template in templates do
		template:Destroy()
	end
	return folder
end

-- A bounded tilt from the ground normal. A slope tips the cluster; a cliff face is
-- clamped so a vein can never end up lying on its side and out of reach of the hit ray.
local function surface_tilt(normal: Vector3?): (number, number)
	if not normal or normal.Magnitude < 0.01 then
		return 0, 0
	end
	local unit = normal.Unit
	local pitch = math.clamp(math.asin(math.clamp(unit.Z, -1, 1)), -0.2, 0.2)
	local roll = math.clamp(-math.asin(math.clamp(unit.X, -1, 1)), -0.2, 0.2)
	return pitch, roll
end

local function make_deposit(position: Vector3, parent: Instance, territory: string, tier: string?, abyss: { zone: string, gem: string, color: { number }, kind: string }?): Deposit
	local model = Instance.new("Model")
	model.Name = "CrystalVein"
	model:SetAttribute("TerritoryId", territory)
	model.Parent = parent

	-- Yaw and tilt come from the placement, so two neighbouring seams never lean the
	-- same way. The ray ignores the vein model itself, so the cluster cannot find itself.
	local yaw = math.rad((math.abs(position.X * 37 + position.Z * 23)) % 360)
	local tiltX, tiltZ = 0, 0
	local okNormal, normal = pcall(function()
		local params = RaycastParams.new()
		params.FilterType = Enum.RaycastFilterType.Exclude
		params.FilterDescendantsInstances = { model }
		params.IgnoreWater = true
		local result = workspace:Raycast(position + Vector3.new(0, 6, 0), Vector3.new(0, -18, 0), params)
		return if result then result.Normal else nil
	end)
	if okNormal then
		tiltX, tiltZ = surface_tilt(normal)
	end
	local cluster = CFrame.new(position) * CFrame.Angles(0, yaw, 0) * CFrame.Angles(tiltX, 0, tiltZ)

	local core = make_part(
		CORE_SIZE,
		position,
		Color3.fromRGB(122, 220, 190),
		Enum.Material.Glass,
		model
	)
	core.Name = "Core"
	core.CanCollide = false
	core.CFrame = cluster * CFrame.new(0, CORE_LIFT, 0) * CFrame.Angles(0, math.rad(24), 0)

	local rock = make_part(
		Vector3.new(4.6, 1.0, 4.6),
		position,
		Color3.fromRGB(70, 74, 88),
		Enum.Material.Slate,
		model
	)
	rock.Name = "Base"
	rock.CanCollide = true
	rock.CFrame = cluster * CFrame.new(0, 0.3, 0)

	local shards: { Part } = {}
	for shardIndex = 1, 8 do
		local angle = (shardIndex - 1) / 8 * math.pi * 2 + 0.35
		local radius = 0.9 + (shardIndex % 3) * 0.24
		local height = 1.1 + (shardIndex % 4) * 0.44
		local width = 0.28 + (shardIndex % 2) * 0.12
		local shard = make_part(
			Vector3.new(width, height, width),
			position,
			Color3.fromRGB(180, 200, 210),
			Enum.Material.Glass,
			model
		)
		shard.Name = "Shard_" .. shardIndex
		shard.CanCollide = false
		shard.Transparency = 0.16
		local outward = math.rad(14 + (shardIndex % 3) * 6)
		shard.CFrame = cluster
			* CFrame.new(math.cos(angle) * radius, 0.45 + height * 0.5, math.sin(angle) * radius)
			* CFrame.Angles(math.cos(angle) * outward, angle, -math.sin(angle) * outward)
		table.insert(shards, shard)
	end

	-- Two rock jaws grip the cluster. They sit below the core's midpoint, so the glowing
	-- crystal stays readable from the swing distance and the seam no longer floats.
	for index, data in ipairs({
		{ offset = Vector3.new(-1.9, 0.9, 0.6), size = Vector3.new(2.6, 2.4, 2.4), yaw = 18 },
		{ offset = Vector3.new(1.9, 0.7, -0.5), size = Vector3.new(2.2, 2.0, 2.2), yaw = -24 },
		{ offset = Vector3.new(0.1, 0.5, -1.5), size = Vector3.new(2.4, 1.7, 1.9), yaw = 8 },
	}) do
		local host = make_part(
			data.size,
			position,
			Color3.fromRGB(62 + index * 5, 66 + index * 4, 70 + index * 3),
			Enum.Material.Rock,
			model
		)
		host.Name = "Outcrop_" .. index
		host.CanCollide = true
		host:SetAttribute("HostRock", true)
		host.CFrame = cluster * CFrame.new(data.offset) * CFrame.Angles(math.rad(index * 3), math.rad(data.yaw), math.rad(index * 2))
	end

	local light = Instance.new("PointLight")
	light.Range = 16
	light.Brightness = 1.4
	light.Color = core.Color
	light.Parent = core

	local sparkles = Instance.new("ParticleEmitter")
	sparkles.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	sparkles.Rate = 7
	sparkles.Lifetime = NumberRange.new(0.4, 1.0)
	sparkles.Speed = NumberRange.new(0.4, 1.4)
	sparkles.Size = NumberSequence.new(0.3)
	sparkles.LightEmission = 1
	sparkles.Color = ColorSequence.new(core.Color)
	sparkles.Parent = core

	-- A world-space HP strip replaces the old hold-E prompt. Players can read the
	-- remaining swings from anywhere they can see the vein, and the final crack is the
	-- only thing that pays the gem.
	local billboard = Instance.new("BillboardGui")
	billboard.Name = "VeinStatus"
	billboard.Size = UDim2.fromOffset(104, 24)
	billboard.StudsOffset = Vector3.new(0, 3.4, 0)
	billboard.AlwaysOnTop = true
	billboard.MaxDistance = 45
	billboard.LightInfluence = 0
	billboard.Parent = core

	local barBack = Instance.new("Frame")
	barBack.Name = "Back"
	barBack.Size = UDim2.fromScale(1, 1)
	barBack.BackgroundColor3 = Color3.fromRGB(8, 12, 20)
	barBack.BackgroundTransparency = 0.12
	barBack.BorderSizePixel = 0
	barBack.ClipsDescendants = true
	barBack.Parent = billboard

	local barCorner = Instance.new("UICorner")
	barCorner.CornerRadius = UDim.new(0, 5)
	barCorner.Parent = barBack

	local barFill = Instance.new("Frame")
	barFill.Name = "Fill"
	barFill.Size = UDim2.fromScale(1, 1)
	barFill.BackgroundColor3 = core.Color
	barFill.BorderSizePixel = 0
	barFill.Parent = barBack

	local barLabel = Instance.new("TextLabel")
	barLabel.Name = "Label"
	barLabel.BackgroundTransparency = 1
	barLabel.Size = UDim2.fromScale(1, 1)
	barLabel.Font = Enum.Font.GothamBold
	barLabel.Text = "Crystal vein 4/4"
	barLabel.TextColor3 = Color3.fromRGB(238, 244, 248)
	barLabel.TextSize = 11
	barLabel.TextStrokeTransparency = 0.35
	barLabel.ZIndex = 2
	barLabel.Parent = barBack

	local burst = Instance.new("ParticleEmitter")
	burst.Name = "ChipBurst"
	burst.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	burst.Rate = 0
	burst.Lifetime = NumberRange.new(0.25, 0.65)
	burst.Speed = NumberRange.new(4, 8)
	burst.SpreadAngle = Vector2.new(65, 65)
	burst.Size = NumberSequence.new(0.18)
	burst.LightEmission = 1
	burst.Color = ColorSequence.new(core.Color)
	burst.Parent = core

	local swing = Sfx.make(SoundAssets, core, "PickaxeSwing", new_sound, TAPERED)
	local impact = Sfx.make(SoundAssets, core, "PickaxeImpact", new_sound, TAPERED)
	local breakSound = Sfx.make(SoundAssets, core, "VeinBreak", new_sound, TAPERED)

	local deposit: Deposit = {
		core = core,
		shards = shards,
		light = light,
		sparkles = sparkles,
		burst = burst,
		billboard = billboard,
		barFill = barFill,
		barLabel = barLabel,
		swing = swing,
		impact = impact,
		breakSound = breakSound,
		active = true,
		hits = DEPOSIT_HITS,
		playerHits = {},
		token = 0,
		rarity = "Common",
		territory = territory,
		tier = tier,
		material = Atlas.material(territory, "Common"),
		baseColor = core.Color,
		abyssZone = nil,
		abyssGem = nil,
		abyssColor = nil,
		abyssKind = nil,
	}
	paint_deposit(deposit, roll_deposit_rarity(deposit))
	if abyss then
		deposit.abyssZone = abyss.zone
		deposit.abyssGem = abyss.gem
		deposit.abyssColor = abyss.color
		deposit.abyssKind = abyss.kind
		local color = Color3.fromRGB(abyss.color[1], abyss.color[2], abyss.color[3])
		deposit.core.Color = color
		deposit.core:SetAttribute("AbyssZone", abyss.zone)
		deposit.core:SetAttribute("AbyssGemName", abyss.gem)
		deposit.core:SetAttribute("AbyssGemKind", abyss.kind)
		deposit.core:SetAttribute("AbyssGemColor", string.format("%d,%d,%d", abyss.color[1], abyss.color[2], abyss.color[3]))
		deposit.core:SetAttribute("MaterialName", abyss.gem)
		deposit.light.Color = color
		deposit.sparkles.Color = ColorSequence.new(color)
		deposit.burst.Color = ColorSequence.new(color)
		deposit.baseColor = color
		deposit.barLabel.Text = string.format("%s  %d/%d", abyss.gem, deposit.hits, DEPOSIT_HITS)
	end

	return deposit
end

-- v58: the air-dome and forge terminals sell the next dive tier. The server owns the
-- price, the current gear and the balance; a client cannot ask for a free tier.
local function buy_dive_gear(player: Player): ()
	local state = states[player]
	if not state then
		return
	end
	local nextGear = Abyss.next_gear(state.diveGear)
	if not nextGear then
		notify(player, state, "Dive gear is already at Mk IV")
		return
	end
	if state.gems < nextGear.cost then
		notify(player, state, string.format("Need %d more gems for %s", nextGear.cost - state.gems, nextGear.name))
		return
	end
	state.gems -= nextGear.cost
	state.diveGear = nextGear.level
	state.dirty = true
	publish(player, state)
	Survival.refill(player)
	notify(player, state, string.format("%s equipped · %ds oxygen · %dm rating", nextGear.name, nextGear.oxygen, nextGear.rating))
end

-- ----------------------------------------------------------------------- shop
-- Forward declaration: the upgrade pad and the join path both rebuild the tier mesh.
local give_pickaxe: (Player, number) -> ()

local function build_shop(parent: Instance, position: Vector3)
	local model = Instance.new("Model")
	model.Name = "PickaxePad"
	model.Parent = parent

	local pad = make_part(Vector3.new(9, 0.7, 9), position, Color3.fromRGB(28, 40, 56), Enum.Material.Metal, model)
	pad.Name = "Pad"
	pad.CanCollide = true

	local ring = make_part(Vector3.new(9.4, 0.15, 9.4), position + Vector3.new(0, 0.41, 0), Color3.fromRGB(70, 220, 255), Enum.Material.Neon, model)
	ring.Name = "Ring"
	ring.CanCollide = false

	local marker = make_part(Vector3.new(0.8, 3.2, 0.8), position + Vector3.new(0, 2.2, 0), Color3.fromRGB(255, 214, 110), Enum.Material.Neon, model)
	marker.Name = "Marker"
	marker.CanCollide = false

	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Upgrade"
	prompt.ObjectText = "Pickaxe"
	prompt.HoldDuration = 0.4
	prompt.MaxActivationDistance = 14
	prompt.RequiresLineOfSight = false
	prompt.Parent = pad
	table.insert(shopPrompts, prompt)
	local purchase = Sfx.make(SoundAssets, pad, "PadPurchase", new_sound, TAPERED)

	prompt.Triggered:Connect(function(player)
		local state = states[player]
		if not state or not player.Character then
			return
		end
		local root = player.Character:FindFirstChild("HumanoidRootPart")
		if not root or not root:IsA("BasePart") or (root.Position - pad.Position).Magnitude > 16 then
			return
		end
		local cost = Mining.pickaxe_cost(state.pickaxe)
		if state.gems < cost then
			announce(player, state, string.format("Need %d more gems for the next pickaxe", cost - state.gems))
			return
		end
		state.gems -= cost
		state.pickaxe += 1
		state.dirty = true
		local character = player.Character
		local backpack = player:FindFirstChildOfClass("Backpack")
		local tool = (character and character:FindFirstChild("Pickaxe")) or (backpack and backpack:FindFirstChild("Pickaxe"))
		if tool and tool:IsA("Tool") then
			tool:SetAttribute("PickaxeLevel", state.pickaxe)
			tool:SetAttribute("PickaxeTier", ToolCatalog.pickaxe_tier(state.pickaxe).name)
		end
		give_pickaxe(player, state.pickaxe)
		local newTools = sync_tools(player, state)
		publish(player, state)
		if #newTools > 0 then
			notify(player, state, "Tool unlocked: " .. table.concat(newTools, ", "))
		end
		purchase:Play()
		announce(player, state, string.format("Pickaxe Lv %d — power %.2fx", state.pickaxe, power_of(state)))
		pad.Color = Color3.new(1, 1, 1)
		task.delay(0.1, function()
			pad.Color = Color3.fromRGB(28, 40, 56)
		end)
	end)
end

-- -------------------------------------------------------------------- travel
-- The five expedition gates are ordinary server-owned pads. The level check happens
-- here, never on the client, and the arrival point comes from the built map rather than
-- from a coordinate in the prompt.
local deep_spawn_for: (string) -> Vector3?
local move_to: (Player, Vector3) -> ()

local function respawn_at(player: Player, state: State)
	if state.zone == "cinder" then
		local tier = Deepworks.tiers()[math.clamp(state.depthTier, 1, #Deepworks.tiers())]
		local deepSpawn = tier and deep_spawn_for(tier.id) or nil
		if deepSpawn then
			move_to(player, deepSpawn)
			return
		end
	end
	local spawn_point = territory_spawns[state.territory]
	local character = player.Character
	if not spawn_point or not character then
		return
	end
	character:PivotTo(CFrame.new(spawn_point + Vector3.new(0, 3, 0)))
	local root = character:FindFirstChild("HumanoidRootPart")
	if root and root:IsA("BasePart") then
		root.AssemblyLinearVelocity = Vector3.zero
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.Jump = false
	end
	local respawn_part = territory_spawn_parts[state.territory]
	if respawn_part then
		player.RespawnLocation = respawn_part
	end
end

local function travel_to(player: Player, destination: string)
	local state = states[player]
	if not state or not player.Character then
		return
	end
	local allowed, reason = Atlas.can_enter(destination, state.pickaxe)
	local territory = Atlas.by_id(destination)
	if not allowed or not territory then
		announce(player, state, reason)
		return
	end
	if state.territory == destination then
		notify(player, state, string.format("You are already in %s", territory.name))
		return
	end

	state.territory = destination
	local first_visit = Persistence.visit(state, destination)
	state.dirty = true
	publish(player, state)
	respawn_at(player, state)

	local message = if first_visit
		then string.format("%s — first expedition", territory.name)
		else string.format("Back in %s", territory.name)
	announce(player, state, message)
	print(string.format("[server] %s travelled to %s (pickaxe %d)", player.Name, destination, state.pickaxe))
end

local function build_travel_gate(
	parent: Instance,
	destination: string,
	at: Vector3,
	yaw: number
)
	local territory = Atlas.require(destination)
	local color = Color3.fromRGB(territory.accent[1], territory.accent[2], territory.accent[3])
	local model = Instance.new("Model")
	model.Name = "ExpeditionGate_" .. destination
	model:SetAttribute("Destination", destination)
	model:SetAttribute("RequiredPickaxe", territory.level)
	model:SetAttribute("GateRole", "AtlasTravel")
	model.Parent = parent

	local apron = make_part(
		Vector3.new(16, 0.24, 13),
		at + Vector3.new(0, 0.12, 0),
		Color3.fromRGB(45, 50, 62),
		Enum.Material.Slate,
		model
	)
	apron.Name = "TravelApron"
	apron.CanCollide = true

	MapKit.arch(model, "GateArch", at, yaw, 12, 12, Color3.fromRGB(66, 70, 82))

	local pad = make_part(Vector3.new(7, 0.5, 7), at + Vector3.new(0, 0.45, 0), color, Enum.Material.Neon, model)
	pad.Name = "TravelPad"
	pad.CanCollide = true
	pad.Transparency = 0.15
	local light = Instance.new("PointLight")
	light.Range = 14
	light.Brightness = 1.2
	light.Color = color
	light.Parent = pad

	local lintel = model:FindFirstChild("Lintel", true)
	if lintel and lintel:IsA("BasePart") then
		local billboard = Instance.new("BillboardGui")
		billboard.Name = "GateSign"
		billboard.Size = UDim2.fromOffset(250, 72)
		billboard.StudsOffset = Vector3.new(0, 1.5, 0)
		billboard.AlwaysOnTop = true
		billboard.MaxDistance = 150
		billboard.Parent = lintel

		local title = Instance.new("TextLabel")
		title.BackgroundTransparency = 1
		title.Size = UDim2.fromScale(1, 0.58)
		title.Font = Enum.Font.GothamBlack
		title.Text = string.upper(territory.name)
		title.TextColor3 = color
		title.TextStrokeTransparency = 0.35
		title.TextScaled = true
		title.Parent = billboard

		local requirement = Instance.new("TextLabel")
		requirement.Position = UDim2.fromScale(0, 0.58)
		requirement.Size = UDim2.fromScale(1, 0.36)
		requirement.BackgroundTransparency = 1
		requirement.Font = Enum.Font.GothamBold
		requirement.Text = if territory.level <= 1 then "OPEN EXPEDITION" else string.format("PICKAXE LV %d", territory.level)
		requirement.TextColor3 = Color3.fromRGB(222, 232, 242)
		requirement.TextScaled = true
		requirement.Parent = billboard
	end

	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Travel"
	prompt.ObjectText = territory.name
	prompt.HoldDuration = 0.4
	prompt.MaxActivationDistance = 13
	prompt.RequiresLineOfSight = false
	prompt.Parent = pad
	prompt.Triggered:Connect(function(player)
		-- The prompt fires on the client, so recheck the player is actually standing on
		-- this pad before moving them; a spoofed trigger must not become free travel.
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if not root or not root:IsA("BasePart") or (root.Position - pad.Position).Magnitude > 16 then
			return
		end
		travel_to(player, destination)
	end)
end

-- Every territory gets a real SpawnLocation so a death never sends a player back to the
-- quarry from the far side of the atlas. They are invisible; the stone arrival ring is the art.
local function build_respawn_points(world: Instance, quarry_spawn: Instance?)
	local folder = Instance.new("Folder")
	folder.Name = "AtlasSpawns"
	folder.Parent = world
	for _, territory in Atlas.list() do
		local spawn_point = territory_spawns[territory.id]
		if territory.id == "quarry" then
			-- Reuse the static SpawnLocation: a second enabled spawn here would make the
			-- default arrival random instead of the courtyard.
			if quarry_spawn and quarry_spawn:IsA("SpawnLocation") then
				territory_spawn_parts.quarry = quarry_spawn
			end
		elseif spawn_point then
			local spawn = Instance.new("SpawnLocation")
			spawn.Name = "AtlasSpawn_" .. territory.id
			spawn.Size = Vector3.new(8, 1, 8)
			spawn.Position = spawn_point - Vector3.new(0, 0.5, 0)
			spawn.Anchored = true
			spawn.CanCollide = false
			spawn.Transparency = 1
			spawn.Neutral = true
			spawn.Duration = 0
			-- Disabled so Roblox never picks an expedition spawn for a joining player. The
			-- server still assigns it as RespawnLocation after travel, and CharacterAdded
			-- teleports the body to the saved territory either way.
			spawn.Enabled = false
			spawn.AllowTeamChangeOnTouch = false
			spawn:SetAttribute("TerritoryId", territory.id)
			spawn.Parent = folder
			territory_spawn_parts[territory.id] = spawn
		end
	end
end

-- ------------------------------------------------------------------ cinder descent
function deep_spawn_for(tierId: string): Vector3?
	if not deepBuild then
		return nil
	end
	local spawn = deepBuild.spawns[tierId]
	return if spawn then spawn + Vector3.new(0, 3, 0) else nil
end

function move_to(player: Player, position: Vector3): ()
	local character = player.Character
	if not character then
		return
	end
	character:PivotTo(CFrame.new(position))
	local root = character:FindFirstChild("HumanoidRootPart")
	if root and root:IsA("BasePart") then
		root.AssemblyLinearVelocity = Vector3.zero
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.Jump = false
	end
end

function cutscene_for(player: Player, state: State, sceneId: string, focus: Vector3?): ()
	if not Cutscenes.by_id(sceneId) then
		return
	end
	state.actionSerial += 1
	local at = focus or Vector3.zero
	player:SetAttribute(
		"CutsceneEvent",
		string.format("%s|%d|%.2f|%.2f|%.2f", sceneId, state.actionSerial, at.X, at.Y, at.Z)
	)
end

local function travel_to_cinder(player: Player, state: State)
	if state.zone == "cinder" then
		notify(player, state, "You are already in the Cinder Descent")
		return
	end
	local allowed, reason = ToolCatalog.can_enter_deep(state.pickaxe)
	if not allowed then
		announce(player, state, reason)
		return
	end
	local spawn = deep_spawn_for("ember")
	if not spawn then
		announce(player, state, "The Cinder lift is not commissioned")
		return
	end
	state.zone = "cinder"
	state.depthTier = 1
	state.dirty = true
	publish(player, state)
	move_to(player, spawn)
	cutscene_for(player, state, "CinderDescent")
	announce(player, state, "The Cinder Descent — Ember Shelf")
end

local function leave_cinder(player: Player, state: State)
	if state.zone ~= "cinder" then
		return
	end
	state.zone = "surface"
	state.depthTier = 0
	state.dirty = true
	publish(player, state)
	respawn_at(player, state)
	announce(player, state, string.format("Back in %s", Atlas.require(state.territory).name))
end

local function use_deep_lift(player: Player, state: State, lift: any)
	if state.zone ~= "cinder" then
		return
	end
	if state.depthTier ~= (if lift.fromTier == "ember" then 1 elseif lift.fromTier == "grotto" then 2 else 3) then
		notify(player, state, "That lift is on another tier")
		return
	end
	if lift.toTier == "surface" then
		leave_cinder(player, state)
		return
	end
	local spawn = deep_spawn_for(lift.toTier)
	if not spawn then
		notify(player, state, "That lift has no arrival platform")
		return
	end
	state.depthTier = if lift.toTier == "ember" then 1 elseif lift.toTier == "grotto" then 2 else 3
	state.dirty = true
	publish(player, state)
	move_to(player, spawn)
	if lift.toTier == "core" then
		cutscene_for(player, state, "LavaGolem")
	end
	announce(player, state, string.format("Cinder Descent — %s", Deepworks.require(lift.toTier).name))
end

local function add_deep_lift_prompt(pad: BasePart, lift: any)
	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "DeepLiftPrompt"
	prompt.ActionText = if lift.toTier == "surface" then "Return" else "Descend"
	prompt.ObjectText = lift.label
	prompt.HoldDuration = 0.35
	prompt.MaxActivationDistance = 13
	prompt.RequiresLineOfSight = false
	prompt.Parent = pad
	prompt.Triggered:Connect(function(player)
		local state = states[player]
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if not state or not root or not root:IsA("BasePart") or (root.Position - pad.Position).Magnitude > 17 then
			return
		end
		use_deep_lift(player, state, lift)
	end)
end

local function build_deep_gate(parent: Instance)
	local model = Instance.new("Model")
	model.Name = "CinderDescentGate"
	model:SetAttribute("DeepGate", true)
	model.Parent = parent
	local at = Vector3.new(28, 0, 72)
	MapKit.arch(model, "DeepGateArch", at, math.rad(8), 15, 12, Color3.fromRGB(74, 58, 54))
	local pad = make_part(Vector3.new(9, 0.6, 9), at + Vector3.new(0, 0.35, 0), Color3.fromRGB(255, 142, 82), Enum.Material.Neon, model)
	pad.Name = "DeepGatePad"
	pad.Transparency = 0.22
	local marker = make_part(Vector3.new(1.4, 5, 1.4), at + Vector3.new(0, 3, 0), Color3.fromRGB(255, 196, 112), Enum.Material.Neon, model)
	marker.Name = "DeepGateMarker"
	marker.CanCollide = false
	local light = Instance.new("PointLight")
	light.Range = 26
	light.Brightness = 1.8
	light.Color = Color3.fromRGB(255, 154, 82)
	light.Parent = marker

	local billboard = Instance.new("BillboardGui")
	billboard.Name = "DeepGateSign"
	billboard.Size = UDim2.fromOffset(260, 76)
	billboard.StudsOffset = Vector3.new(0, 2, 0)
	billboard.AlwaysOnTop = true
	billboard.MaxDistance = 180
	billboard.Parent = marker
	local title = Instance.new("TextLabel")
	title.BackgroundTransparency = 1
	title.Size = UDim2.fromScale(1, 0.62)
	title.Font = Enum.Font.GothamBlack
	title.Text = "CINDER DESCENT"
	title.TextColor3 = Color3.fromRGB(255, 190, 112)
	title.TextScaled = true
	title.Parent = billboard
	local sub = Instance.new("TextLabel")
	sub.BackgroundTransparency = 1
	sub.Position = UDim2.fromScale(0, 0.62)
	sub.Size = UDim2.fromScale(1, 0.34)
	sub.Font = Enum.Font.GothamBold
	sub.Text = string.format("PICKAXE LV %d · THREE TIERS", ToolCatalog.deep_requirement())
	sub.TextColor3 = Color3.fromRGB(230, 216, 202)
	sub.TextScaled = true
	sub.Parent = billboard

	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "DeepGatePrompt"
	prompt.ActionText = "Descend"
	prompt.ObjectText = "Cinder Descent"
	prompt.HoldDuration = 0.45
	prompt.MaxActivationDistance = 14
	prompt.RequiresLineOfSight = false
	prompt.Parent = pad
	prompt.Triggered:Connect(function(player)
		local state = states[player]
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if not state or not root or not root:IsA("BasePart") or (root.Position - pad.Position).Magnitude > 18 then
			return
		end
		travel_to_cinder(player, state)
	end)
end

-- ---------------------------------------------------------------------- world
local function build_world()
	local old = workspace:FindFirstChild("HiddenGemsWorld")
	if old then
		old:Destroy()
	end
	local world = Instance.new("Folder")
	world.Name = "HiddenGemsWorld"
	world.Parent = workspace
	-- v53 Cinder Descent pass: three territories plus the deep expedition, cards and tools.
	world:SetAttribute("BuildVersion", BUILD_VERSION)
	world:SetAttribute("AtlasTerritories", Atlas.count())

	-- The floor and spawn are static Workspace children, so a script failure can never leave
	-- the server with no ground and no character. Keep them out of HiddenGemsWorld: that
	-- folder is destroyed at the top of a rebuild, and safety geometry must survive it.
	local fallbackFloor = workspace:FindFirstChild("FallbackFloor")
	if fallbackFloor and fallbackFloor:IsA("Part") then
		fallbackFloor.Anchored = true
		fallbackFloor.CanCollide = true
		fallbackFloor.Color = Color3.fromRGB(43, 47, 60)
		fallbackFloor.Material = Enum.Material.Slate
	else
		local ground = make_part(
			Vector3.new(260, 2, 260),
			Vector3.new(0, -1, 0),
			Color3.fromRGB(43, 47, 60),
			Enum.Material.Slate,
			workspace
		)
		ground.Name = "FallbackFloor"
	end

	local fallbackSpawn = workspace:FindFirstChild("FallbackSpawn")
	if fallbackSpawn and fallbackSpawn:IsA("SpawnLocation") then
		fallbackSpawn.Anchored = true
		fallbackSpawn.CanCollide = true
		fallbackSpawn.Enabled = true
		fallbackSpawn.Neutral = true
		fallbackSpawn.Duration = 0
		fallbackSpawn.Color = Color3.fromRGB(47, 59, 77)
		fallbackSpawn.Material = Enum.Material.Slate
	else
		local spawn = Instance.new("SpawnLocation")
		spawn.Size = Vector3.new(18, 1, 18)
		spawn.Position = Vector3.new(0, 0.5, 18)
		spawn.Anchored = true
		spawn.Neutral = true
		spawn.Duration = 0
		spawn.Color = Color3.fromRGB(47, 59, 77)
		spawn.Material = Enum.Material.Slate
		spawn.TopSurface = Enum.SurfaceType.Smooth
		spawn.Name = "FallbackSpawn"
		spawn.Parent = workspace
	end

	-- The map is a separate module so the quarry, tunnel, camp and mesh loading can be
	-- inspected without reading the gameplay state machine. A failed map build must not
	-- take the veins or player state with it: keep going on the safety floor.
	local mapOk, builtMap = pcall(WorldMap.build, world)
	local scenery: any = nil
	if mapOk then
		scenery = builtMap
		pickaxe_template = scenery.pickaxe
	else
		pickaxe_template = nil
		warn("[server] map build failed; keeping the safety floor: " .. tostring(builtMap))
	end
	load_pickaxe_templates()
	if pickaxe_templates.stone then
		pickaxe_template = pickaxe_templates.stone
	end

	local templates: MapKit.TemplateMap = if scenery then scenery.templates else {}

	-- Quarry arrival state. FallbackSpawn is static, so it is also the quarry respawn point.
	territory_spawns.quarry = Vector3.new(0, 0, 18)
	territory_floors.quarry = 0
	local quarrySpawn = workspace:FindFirstChild("FallbackSpawn")
	if quarrySpawn and quarrySpawn:IsA("SpawnLocation") then
		territory_spawn_parts.quarry = quarrySpawn
	end

	local ringPositions = {
		Vector3.new(-27, 0, -8),
		Vector3.new(-16, 0, -26),
		Vector3.new(0, 0, -32),
		Vector3.new(17, 0, -25),
		Vector3.new(28, 0, -7),
		Vector3.new(4, 0, 4),
	}
	for _, at in ringPositions do
		table.insert(deposits, make_deposit(at, world, "quarry"))
	end

	-- The surface is now a seven-island archipelago: a failed build must not stop the
	-- quarry, gates or saves from coming up.
	local wildsOk, wildsBuilt = pcall(Archipelago.build, world, templates)
	local wildsVeinCount = 0
	if wildsOk then
		for _, at in wildsBuilt.veins do
			table.insert(deposits, make_deposit(at, wildsBuilt.folder, "quarry"))
		end
		wildsVeinCount = #wildsBuilt.veins
		world:SetAttribute("WildsBiomes", #wildsBuilt.biomes)
		world:SetAttribute("WildsVeinCount", wildsVeinCount)
	else
		warn("[server] Verdant Wilds build failed; the quarry stays playable: " .. tostring(wildsBuilt))
	end

	-- v58 Abyssal Forge. It replaces the retired flat -20 seafloor with one continuous
	-- water column, adds six marine bands and the open-ocean volcano. Every seam goes
	-- through make_deposit, so mining authority is unchanged.
	local abyssOk, abyssBuilt = pcall(AbyssWorld.build, world, {
		make_vein = function(spec)
			-- The Abyss data tables carry {x, y, z}; the deposit builder needs a Vector3.
			local at = if typeof(spec.at) == "Vector3" then spec.at else Vector3.new(spec.at.x, spec.at.y, spec.at.z)
			table.insert(deposits, make_deposit(at, spec.parent, "quarry", nil, {
				zone = spec.zone,
				gem = spec.gemName,
				color = spec.gemColor,
				kind = spec.kind,
			}))
		end,
		terminal = function(player: Player, _structure: any)
			buy_dive_gear(player)
		end,
		elevator = function(player: Player, _structure: any)
			local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
			if root and root:IsA("BasePart") then
				root.CFrame = CFrame.new(0, -760, -900)
				notify(player, states[player], "Ruin elevator: trench wall")
			end
		end,
	})
	if abyssOk then
		abyssBuild = abyssBuilt
		world:SetAttribute("AbyssZones", #Abyss.zones())
		world:SetAttribute("AbyssMarineSeams", #abyssBuilt.marineSeams)
		world:SetAttribute("AbyssIgnisSeams", #abyssBuilt.ignisSeams)
	else
		warn("[server] Abyssal Forge build failed; the archipelago stays playable: " .. tostring(abyssBuilt))
	end
	local npcOk, npcBuilt = pcall(RegionNPCs.build, world)
	if npcOk then
		world:SetAttribute("RegionNpcCount", npcBuilt.count)
	else
		warn("[server] regional NPC build failed: " .. tostring(npcBuilt))
	end

	-- Wildlife is cosmetic, but it is part of the frontier's readability: the meadow,
	-- pines, lake, reef and sky each get a deterministic resident creature. A failure is
	-- isolated so mining and vehicles still come up.
	local wildlifeOk, wildlifeBuilt = pcall(Wildlife.build, world)
	if wildlifeOk then
		world:SetAttribute("WildlifeSpecies", 6)
		world:SetAttribute("WildlifeCount", wildlifeBuilt:GetAttribute("CreatureCount"))
	else
		warn("[server] Wildlife build failed; the frontier stays playable: " .. tostring(wildlifeBuilt))
	end

	build_shop(world, Vector3.new(22, 0, 20))
	build_cave_props(world)

	-- Each expedition map is built independently. A failure leaves that territory's gate
	-- unbuilt, while the quarry and the other territory keep running.
	local gates: { { to: string, at: Vector3, yaw: number } } = {
		{ to = "hollow", at = Vector3.new(-22, 0, 8), yaw = math.rad(90) },
	}
	local function build_expedition(builder: any, id: string, displayName: string)
		local ok, built = pcall(builder.build, world, templates)
		if not ok then
			warn(string.format("[server] %s build failed; its gate stays closed: %s", displayName, tostring(built)))
			return
		end
		territory_spawns[id] = built.spawn
		territory_floors[id] = built.floorY
		if built.hazardY then
			territory_hazards[id] = built.hazardY
		end
		for _, at in built.veins do
			-- Nest veins under their territory folder: the inspector (and anyone reading the
			-- DataModel) can then count each expedition's six veins and HP bars directly.
			table.insert(deposits, make_deposit(at, built.folder, id))
		end
		build_shop(world, built.upgrade)
		for _, gate in built.gates do
			table.insert(gates, gate)
		end
		print(string.format("[server] %s built: %d veins", displayName, #built.veins))
	end

	build_expedition(HollowLanterns, "hollow", "Hollow Lanterns")
	build_expedition(LostMeridian, "meridian", "Lost Meridian")

	-- The Cinder Descent is a fourth landmark expedition, not a fourth Atlas roster.
	-- It uses the same deposit factory but its own lift state and three-tier layout.
	local deepOk, deepBuilt = pcall(CinderCore.build, world)
	if deepOk then
		deepBuild = deepBuilt
		for _, at in deepBuild.veins do
			local tier = Deepworks.tier_for_depth(at.Y)
			table.insert(deposits, make_deposit(at, deepBuild.folder, "meridian", if tier then tier.id else nil))
		end
		world:SetAttribute("CinderTiers", #Deepworks.tiers())
		world:SetAttribute("CinderVeinCount", #deepBuild.veins)
		for _, lift in deepBuild.lifts do
			local liftModel = deepBuild.folder:FindFirstChild("Lifts"):FindFirstChild("DeepLift_" .. lift.fromTier .. "_" .. lift.toTier)
			local pad = liftModel and liftModel:FindFirstChild("LiftPad")
			if pad and pad:IsA("BasePart") then
				add_deep_lift_prompt(pad, lift)
			end
		end
		local returnLift = deepBuild.folder:FindFirstChild("Lifts"):FindFirstChild("SurfaceReturnLift")
		local returnPad = returnLift and returnLift:FindFirstChild("LiftPad")
		if returnPad and returnPad:IsA("BasePart") then
			add_deep_lift_prompt(returnPad, { fromTier = "ember", toTier = "surface", at = deepBuild.returnPad, label = "RETURN · VERDANT REACH" })
		end
		local bossPart = deepBuild.boss.PrimaryPart
		if bossPart then
			local bossPrompt = Instance.new("ProximityPrompt")
			bossPrompt.Name = "WardenPrompt"
			bossPrompt.ActionText = "Awaken"
			bossPrompt.ObjectText = "The Abyssal Warden"
			bossPrompt.HoldDuration = 1.1
			bossPrompt.MaxActivationDistance = 18
			bossPrompt.RequiresLineOfSight = false
			bossPrompt.Parent = bossPart
			bossPrompt.Triggered:Connect(function(player)
				local state = states[player]
				local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
				if not state or not root or not root:IsA("BasePart") or (root.Position - bossPart.Position).Magnitude > 22 then
					return
				end
				if state.zone ~= "cinder" or state.depthTier ~= 3 then
					notify(player, state, "The Warden only answers in the Molten Abyssal Core")
					return
				end
				deepBuild.boss:SetAttribute("Dormant", false)
				cutscene_for(player, state, "LavaGolem")
				announce(player, state, "The Abyssal Warden wakes — the core is listening")
			end)
		end
	else
		warn("[server] Cinder Descent build failed; the Atlas remains playable: " .. tostring(deepBuilt))
	end

	-- Crown Isle: the terraced floating crater west of Skyreach. It is built before the
	-- descent so the shaft mouth lands on the finished cloud platform. A failed island
	-- build leaves its portal unbuilt but does not stop the quarry or any other map.
	-- The hand-built mine hub from the BETA place is now source, not only a file. It lands at the
	-- coast so the harbour pier, the vehicle pads and the mine mouth are one short walk.
	local hubOk, hubBuilt = pcall(function()
		local hubFolder = Instance.new("Folder")
		hubFolder.Name = "MineHub"
		hubFolder.Parent = world
		local count = HubMap.build(hubFolder, Vector3.new(0, 0.5, 240))
		world:SetAttribute("MineHubParts", count)
		world:SetAttribute("MineHubAnchor", Vector3.new(0, 0.5, 240))
		return count
	end)
	if not hubOk then
		warn("[world] mine hub build failed: " .. tostring(hubBuilt))
	end

	-- The cavern under the hub: three tiers, a shaft you walk into, a hidden pocket per tier and
	-- one shared collapse timer.
	local cavernOk, cavernBuilt = pcall(function()
		local cavernRoot = Cavern.build(world, Vector3.new(0, 0.5, 240))
		Cavern.start(cavernRoot)
		world:SetAttribute("CavernTiers", cavernRoot:GetAttribute("TierCount"))
		return cavernRoot
	end)
	if not cavernOk then
		warn("[world] cavern build failed: " .. tostring(cavernBuilt))
	end

	local crownOk, crownBuilt = pcall(CrownIsle.build, world, templates, {
		notify = function(player: Player, text: string)
			local state = states[player]
			if state then
				notify(player, state, text)
			end
		end,
	})
	if crownOk then
		for _, at in crownBuilt.veins do
			table.insert(deposits, make_deposit(at, crownBuilt.folder, "quarry"))
		end
		world:SetAttribute("CrownIsle", true)
		world:SetAttribute("CrownSeamCount", #crownBuilt.veins)
		world:SetAttribute("CrownBlocks", crownBuilt.blocks)
		world:SetAttribute("CrownRays", crownBuilt.rays)
		print(string.format("[server] Crown Isle built: %d seams, %d blocks", #crownBuilt.veins, crownBuilt.blocks))
	else
		warn("[server] Crown Isle build failed; the quarry and Skyreach stay playable: " .. tostring(crownBuilt))
	end

	-- Ember Isle: the volcanic island on the far side of the ocean. Its seams go through
	-- the same deposit factory as every other vein, with the volcano weight band, so the
	-- roll, the hit path and the payout stay one code path.
	local volcanoOk, volcanoBuilt = pcall(VolcanoIsle.build, world, templates, {
		notify = function(player: Player, text: string)
			local state = states[player]
			if state then
				notify(player, state, text)
			end
		end,
	})
	if volcanoOk then
		for _, at in volcanoBuilt.veins do
			table.insert(deposits, make_deposit(at, volcanoBuilt.folder, "volcano", "volcano"))
		end
		world:SetAttribute("VolcanoIsle", true)
		world:SetAttribute("VolcanoSeamCount", #volcanoBuilt.veins)
		world:SetAttribute("VolcanoBlocks", volcanoBuilt.blocks)
		print(string.format("[server] Ember Isle built: %d seams, %d blocks", #volcanoBuilt.veins, volcanoBuilt.blocks))
	else
		warn("[server] Ember Isle build failed; every other map stays playable: " .. tostring(volcanoBuilt))
	end

	-- The Endless Descent: a round shaft in the Crown Isle crater with eight cut floors.
	-- Its seams go through the same deposit factory as every other vein, so mining
	-- authority, HP bars and the break payout stay one code path.
	local descentOk, descentBuilt = pcall(EndlessDescent.build, world, {
		notify = function(player: Player, text: string)
			local state = states[player]
			if state then
				notify(player, state, text)
			end
		end,
	})
	if descentOk then
		for _, at in descentBuilt.veins do
			table.insert(deposits, make_deposit(at, descentBuilt.folder, "meridian", DescentPlan.tier_for_y(at.Y)))
		end
		world:SetAttribute("DescentFloors", descentBuilt.floors)
		world:SetAttribute("DescentDepth", descentBuilt.depth)
		world:SetAttribute("DescentVeinCount", #descentBuilt.veins)
		world:SetAttribute("DescentBlocks", descentBuilt.blocks)
		print(string.format(
			"[server] Endless Descent built: %d floors, %d veins, %d blocks, first floor y=%d",
			descentBuilt.floors,
			#descentBuilt.veins,
			descentBuilt.blocks,
			descentBuilt.depth
		))
	else
		warn("[server] Endless Descent build failed; the quarry stays playable: " .. tostring(descentBuilt))
	end

	build_deep_gate(world)

	-- The Wilds garage is server-owned and starts empty; each terminal spawns one of the
	-- three physical vehicles and assigns it to the player who paid the prompt.
	local garageOk, garage = pcall(VehicleBay.build, world)
	if not garageOk then
		warn("[server] Wilds Garage build failed: " .. tostring(garage))
	end

	-- Gates are built only for territories that actually produced a spawn.
	local gateFolder = Instance.new("Folder")
	gateFolder.Name = "ExpeditionGates"
	gateFolder.Parent = world
	for _, gate in gates do
		if territory_spawns[gate.to] then
			build_travel_gate(gateFolder, gate.to, gate.at, gate.yaw)
		end
	end

	build_respawn_points(world, quarrySpawn)

	local crewOptions = {
		pickaxe = pickaxe_template,
		lantern = if scenery then scenery.templates.Lantern else nil,
		on_strike = npc_strike_at,
	}
	local crewOk, crew = pcall(Characters.start, world, crewOptions)
	if not crewOk then
		warn("[server] crew build failed; the map and veins keep running: " .. tostring(crew))
	end

	-- The v55 living layer owns its own server folder and per-player guide state. It is
	-- separate from the mining loop so a failed mythical build cannot take the veins down.
	local livingOk, livingErr = pcall(LivingWorld.start, world, {
		actionRemote = actionRemote :: RemoteEvent,
		publish = function(player: Player, state: any)
			publish(player, state)
		end,
		notify = function(player: Player, state: any, message: string)
			notify(player, state, message)
		end,
	})
	if not livingOk then
		warn("[server] Living World build failed; the mine keeps running: " .. tostring(livingErr))
	end

	-- v59 asset forge: every runtime visual family gets the same catalog identity as its
	-- Hero sheet. It adds only cosmetic details and reports gaps; it does not touch mining,
	-- rewards, prompts or physics.
	local forgeOk, forgeReport = pcall(AssetForgeRuntime.apply, world)
	if forgeOk and type(forgeReport) == "table" then
		print(
			string.format(
				"[server] Asset forge: %d catalog specs, %d mapped, %d instances, %d candidate misses, %d untagged containers",
				forgeReport.catalogCount,
				forgeReport.mappedSpecs,
				forgeReport.taggedInstances,
				forgeReport.unmapped,
				forgeReport.untaggedVisuals
			)
		)
	else
		warn("[server] Asset forge pass skipped: " .. tostring(forgeReport))
	end

	-- Start in mid-morning, then run a seven-minute server-wide day/night cycle. The
	-- headless inspector calls Boot.build_world too, so only a running game starts the
	-- loop. IsRunning is true in Studio Play and on a live server, false in edit mode.
	DayNight.apply(0.18)
	if RunService:IsRunning() then
		DayNight.start(420, 0.18)
	end
	-- v57 presentation is the single owner of the effects and the environment grade.
	-- DayNight still owns the clock, brightness, fog and atmosphere curve.
	Archipelago.presentation()

	print(
		string.format(
			"[server] World Atlas built: %d territories, %d veins (%d wilds), %d gates, 9 biomes",
			Atlas.count(),
							#deposits,
				wildsVeinCount,
				#gateFolder:GetChildren()
		)
	)
end

-- --------------------------------------------------------------------- join
type SwingTrack = {
	animator: Animator,
	rig: Enum.HumanoidRigType,
	track: AnimationTrack,
}

-- One loaded track per player/rig, reused for every swing. Loading a fresh track
-- on every click eventually hits the Animator's 256-track limit and the swing goes
-- silent; this keeps the animation alive for the whole session.
local swingTracks: { [Player]: SwingTrack } = {}

local function play_swing_animation(player: Player, character: Model): ()
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	local animator = humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		return
	end
	local rig = humanoid.RigType
	local cached = swingTracks[player]
	if cached and cached.animator == animator and cached.rig == rig then
		cached.track:Stop(0.05)
		cached.track:Play(0.05)
		return
	end
	if cached then
		cached.track:Stop(0.05)
		swingTracks[player] = nil
	end
	local animation = Instance.new("Animation")
	animation.AnimationId = string.format(
		"rbxassetid://%d",
		if humanoid.RigType == Enum.HumanoidRigType.R6 then SWING_R6 else SWING_R15
	)
	local ok, track = pcall(function()
		return animator:LoadAnimation(animation)
	end)
	animation:Destroy()
	if not ok or not track then
		warn("[server] player swing animation did not load: " .. tostring(track))
		return
	end
	track.Priority = Enum.AnimationPriority.Action
	track.Looped = false
	track:Play(0.05)
	swingTracks[player] = { animator = animator, rig = rig, track = track }
end

give_pickaxe = function(player: Player, level: number)
	local backpack = player:FindFirstChildOfClass("Backpack")
	if not backpack then
		return
	end
	local tier = ToolCatalog.pickaxe_tier(level)
	local existing = backpack:FindFirstChild("Pickaxe")
	if not existing and player.Character then
		existing = player:FindFirstChild("Pickaxe")
	end
	local wasEquipped = existing ~= nil and player.Character ~= nil and existing.Parent == player.Character
	if existing and existing:IsA("Tool") then
		local existingTier = existing:GetAttribute("PickaxeTierId")
		if existingTier == tier.id then
			existing:SetAttribute("PickaxeLevel", level)
			existing:SetAttribute("PickaxeTier", tier.name)
			return
		end
		-- A tier change is a real mesh swap. Rebuild instead of relabelling the old
		-- silhouette; the new Tool keeps the same name so the server still finds it.
		existing:Destroy()
	end

	local tool = PickaxeFactory.new(pickaxe_templates[tier.id] or pickaxe_template, level)
	tool:SetAttribute("PickaxeTier", tier.name)
	AssetForgeRuntime.tag_tool(tool)
	tool.Parent = backpack
	if wasEquipped and player.Character then
		local humanoid = player.Character:FindFirstChildOfClass("Humanoid")
		if humanoid then
			humanoid:EquipTool(tool)
		end
	end
	tool.Activated:Connect(function()
		local character = player.Character
		if not character then
			return
		end
		play_swing_animation(player, character)
		try_mine(player)
	end)
end

local function setup_player(player: Player)
	if states[player] or loading[player] then
		return
	end
	-- Assign the quarry before the DataStore wait: a slow save read must not let Roblox's
	-- default spawn selection decide where a new player starts. Expedition spawns are
	-- disabled, so Verdant Reach is the only enabled arrival.
	local quarry_respawn = territory_spawn_parts.quarry
	if quarry_respawn then
		player.RespawnLocation = quarry_respawn
	end
	loading[player] = true
	local state = load_state(player)
	if player.Parent == nil then
		loading[player] = nil
		return
	end
	states[player] = state
	loading[player] = nil

	local stats = Instance.new("Folder")
	stats.Name = "leaderstats"
	stats.Parent = player

	local gems = Instance.new("IntValue")
	gems.Name = "Gems"
	gems.Value = state.gems
	gems.Parent = stats

	local power = Instance.new("NumberValue")
	power.Name = "Power"
	power.Value = power_of(state)
	power.Parent = stats

	publish(player, state)
	LivingWorld.bind(player, state)
	announce(player, state, "Mine a glowing vein to find your first gem")

	local function apply_character(character: Model)
		swingTracks[player] = nil
		local humanoid = character:WaitForChild("Humanoid")
		if humanoid and humanoid:IsA("Humanoid") then
			humanoid.WalkSpeed = 24
			humanoid.JumpPower = 55
		end
		task.defer(function()
			-- Place the body before any inventory wait, so a missing Backpack can never strand
			-- the player at a stale or random spawn.
			respawn_at(player, state)
			local backpack = player:WaitForChild("Backpack", 5)
			if not backpack then
				return
			end
			give_pickaxe(player, state.pickaxe)
			local addedTools = sync_tools(player, state)
			if #addedTools > 0 then
				notify(player, state, "Tool unlocked: " .. table.concat(addedTools, ", "))
			end
			local tool = backpack:FindFirstChild("Pickaxe")
			if tool and humanoid and humanoid:IsA("Humanoid") then
				humanoid:EquipTool(tool)
			end
		end)
	end
	player.CharacterAdded:Connect(apply_character)
	if player.Character then
		apply_character(player.Character)
	end

	-- CharacterAutoLoads is explicitly on, but a player who connects during a slow server
	-- start can still arrive without a body. A delayed, guarded LoadCharacter is the last
	-- safety net; it never duplicates a character that already exists.
	task.delay(2, function()
		if player.Parent and not player.Character then
			local ok, err = pcall(function()
				player:LoadCharacter()
			end)
			if not ok then
				warn("[server] could not load character for " .. player.Name .. ": " .. tostring(err))
			end
		end
	end)
end

local function autosave()
	for player, state in pairs(states) do
		save_state(player, state)
	end
	task.delay(SAVE_INTERVAL, autosave)
end

-- Resonance is a live rhythm, not a permanent buff. Clear the replicated chain when the
-- 1.6-second window lapses so an idle player does not keep a stale meter on screen.
local function watch_chains()
	while true do
		task.wait(0.5)
		local now = os.clock()
		for player, state in pairs(states) do
			if state.mineChain > 0 and now - state.lastStrikeAt > Mining.chainWindow then
				state.mineChain = 0
				player:SetAttribute("MineChain", 0)
			end
		end
	end
end

-- A player who slips off the ruins or clips out of the cavern is returned to that
-- territory's arrival point instead of falling forever. This is a safety net, not a
-- gameplay mechanic: the shaft bottom is below its hazard line and lifts the player out.
local function watch_falls()
	while true do
		task.wait(1.5)
		for player, state in pairs(states) do
			local character = player.Character
			local root = character and character:FindFirstChild("HumanoidRootPart")
			if root and root:IsA("BasePart") then
				-- The abyss is swimmable water, not a missing floor. Do not teleport a diver
				-- back to the quarry just because they are far below the old land floor.
				if state.zone ~= "cinder" and (root.Position.Y < -2 or player:GetAttribute("Submerged") == true) then
					continue
				end
				if state.zone == "cinder" then
					local tier = Deepworks.tiers()[math.clamp(state.depthTier, 1, #Deepworks.tiers())]
					if tier and root.Position.Y < tier.y - 45 then
						respawn_at(player, state)
						notify(player, state, "The lift current pulls you back to the shelf")
					end
				else
					local floor = territory_floors[state.territory] or -1
					local hazard = territory_hazards[state.territory]
					if root.Position.Y < floor - 60 or (hazard ~= nil and root.Position.Y < hazard) then
						respawn_at(player, state)
						notify(player, state, "The shaft current lifts you back to the rim")
					end
				end
			end
		end
	end
end

local function distance_to_part(part: BasePart, point: Vector3): number
	local localPoint = part.CFrame:PointToObjectSpace(point)
	local half = part.Size / 2
	local clamped = Vector3.new(
		math.clamp(localPoint.X, -half.X, half.X),
		math.clamp(localPoint.Y, -half.Y, half.Y),
		math.clamp(localPoint.Z, -half.Z, half.Z)
	)
	return (localPoint - clamped).Magnitude
end

local function watch_heat()
	while true do
		task.wait(1.6)
		if deepBuild then
			for player, state in pairs(states) do
				if state.zone == "cinder" and state.depthTier == 3 then
					local character = player.Character
					local root = character and character:FindFirstChild("HumanoidRootPart")
					local humanoid = character and character:FindFirstChildOfClass("Humanoid")
					if root and root:IsA("BasePart") and humanoid and humanoid.Health > 0 then
						for _, zone in deepBuild.heatZones do
							-- Measure to the fissure's actual strip, not its centre: a 24-stud
							-- fissure would otherwise stop burning only 25 studs from its middle.
							if zone.Parent and distance_to_part(zone, root.Position) < 25 then
								local petra = state.deck[1] == "petra"
								humanoid:TakeDamage(if petra then 2 else 4)
								if os.clock() - state.lastNotice > 4 then
									state.lastNotice = os.clock()
									notify(player, state, "Heat warning — move off the magma crust")
								end
								break
							end
						end
					end
				end
			end
		end
	end
end

local worldOk, worldErr = pcall(build_world)
if not worldOk then
	-- The static floor, spawn and edit-view map stay in Workspace, so players still land
	-- somewhere and the place does not become a void.
	warn("[server] world build failed: " .. tostring(worldErr))
else
	-- The interactive world is complete. Remove the edit-view preview so the two maps do not
	-- overlap in a live server. If the build failed, the preview deliberately stays.
	local staticMap = workspace:FindFirstChild("StaticMap")
	if staticMap then
		staticMap:Destroy()
	end
end

-- The start page can reveal PLAY now: the world geometry and its props exist. Starting the
-- wildlife and vehicle loops after this does not change what the first frame shows.
game:GetService("Workspace"):SetAttribute("WorldReady", true)

-- Open the store only after the world exists. If DataStore is unavailable, the map and
-- character still load and the session runs read-only instead of losing the whole place.
local storeOk, storeErr = pcall(function()
	store = DataStoreService:GetDataStore(STORE_NAME)
end)
if not storeOk then
	warn("[server] DataStore unavailable; progress will not be saved: " .. tostring(storeErr))
end

Players.PlayerAdded:Connect(setup_player)
for _, player in Players:GetPlayers() do
	setup_player(player)
end

Players.PlayerRemoving:Connect(function(player)
	loading[player] = nil
	swingTracks[player] = nil
	utilityLast[player] = nil
	LivingWorld.unbind(player)
	local state = states[player]
	if state then
		save_state(player, state)
		states[player] = nil
	end
end)

-- A headless Luau Execution task is not a running game. IsRunning keeps BindToClose
-- and every recurring loop available in Studio Play and on a live server, while leaving
-- an edit-mode/headless world build free of scheduled work.
Survival.start({
	getGear = function(player: Player): number
		local state = states[player]
		return if state then state.diveGear else 0
	end,
	notify = function(player: Player, message: string)
		local state = states[player]
		if state then
			notify(player, state, message)
		end
	end,
})
CompanionMiners.start({
	pickaxe = pickaxe_template,
	get_leader = function(player: Player): CompanionMiners.Leader?
		local state = states[player]
		if not state or #state.deck == 0 then
			return nil
		end
		local id = state.deck[1]
		local gem = Mining.by_id(id)
		local card = Cards.by_id(id)
		if not gem or not card or not state.discovered[id] then
			return nil
		end
		return { id = id, name = gem.name, color = gem.color, element = card.element }
	end,
	find_vein = function(player: Player, from: Vector3, range: number): any?
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if not root or not root:IsA("BasePart") then
			return nil
		end
		local nearest: any = nil
		local best = range
		for _, deposit in deposits do
			if deposit.active and (root.Position - deposit.core.Position).Magnitude < 48 then
				local distance = (deposit.core.Position - from).Magnitude
				if distance <= best then
					best = distance
					nearest = deposit
				end
			end
		end
		return nearest
	end,
	strike = function(player: Player, deposit: any)
		local state = states[player]
		if not state or not deposit or not deposit.active then
			return
		end
		local broken = damage_vein(deposit, player, math.max(0.65, power_of(state) * 0.35))
		deposit.playerHits[player] = (deposit.playerHits[player] or 0) + 1
		if broken then
			award_deposit(player, deposit)
		end
	end,
	notify = function(player: Player, message: string)
		local state = states[player]
		if state then
			notify(player, state, message)
		end
	end,
})
MuseSummon.start({
	get_muse = function(player: Player): (string?, number)
		local state = states[player]
		if not state then
			return nil, 0
		end
		local id = player:GetAttribute("MuseId")
		if typeof(id) ~= "string" or id == "" then
			return nil, 0
		end
		local data = player:GetAttribute("MuseData")
		local bonds = if typeof(data) == "string" then Muses.decode(data) else {}
		return id, Muses.rank(bonds[id] or 0)
	end,
	notify = function(player: Player, message: string)
		local state = states[player]
		if state then
			notify(player, state, message)
		end
	end,
})

if RunService:IsRunning() then
	game:BindToClose(function()
		for player, state in pairs(states) do
			save_state(player, state)
		end
		task.wait(1)
	end)
	task.delay(SAVE_INTERVAL, autosave)
	task.spawn(watch_falls)
	task.spawn(watch_heat)
	task.spawn(watch_chains)
	VehicleBay.start()
	Wildlife.start({
	notify = function(player: Player, message: string)
		local state = states[player]
		if state then
			notify(player, state, message)
		end
	end,
})
	MythicalSightings.start({
		notify = function(player: Player, message: string)
			local state = states[player]
			if state then
				notify(player, state, message)
			end
		end,
	})
	RegionNPCs.start()
end
print("[server] Hidden Gems ready: three territories, seven-island archipelago, Cinder Descent, cards, tools, seven vehicles, wildlife, twelve original gems")
return {}
