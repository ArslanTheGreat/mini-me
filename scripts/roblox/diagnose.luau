-- Runs inside a Luau Execution task for the published place.
-- A task loads the real DataModel but does not auto-run the place's scripts. The place keeps
-- its startup in ServerScriptService.Server.Boot (a ModuleScript), so requiring that module
-- here runs the exact production boot: world, veins, shop, state wiring and all.
--
-- The return value is a structured assertion, not just text: a task can finish COMPLETE while
-- the world is missing. The client (scripts/lib/luau_cloud.py) treats ok=false as a failure,
-- so a completed task can never hide a broken boot.

local report = {}
local failures: { string } = {}

local function add(key: string, value: any)
	table.insert(report, string.format("%s=%s", key, tostring(value)))
end

local function check(label: string, condition: boolean)
	if condition then
		add("check", label .. "=ok")
	else
		add("check", label .. "=FAILED")
		table.insert(failures, label)
	end
end

local function attempt(label: string, fn: () -> any, fatal: boolean?)
	local ok, result = pcall(fn)
	if ok then
		add(label, result)
	else
		add(label, "ERROR: " .. tostring(result))
		if fatal ~= false then
			table.insert(failures, label)
		end
	end
	return ok
end

local function count(instance: Instance): number
	local total = 0
	for _ in instance:GetDescendants() do
		total += 1
	end
	return total
end

local function count_spawns(): number
	local total = 0
	for _, item in game:GetService("Workspace"):GetDescendants() do
		if item:IsA("SpawnLocation") then
			total += 1
		end
	end
	return total
end

local workspace = game:GetService("Workspace")
local players = game:GetService("Players")
local staticMap = workspace:FindFirstChild("StaticMap")
add("place_version", game.PlaceVersion)
check("static edit-view map", staticMap ~= nil and #staticMap:GetChildren() >= 6)
check("Players.CharacterAutoLoads", players.CharacterAutoLoads)
add("job_id", if game.JobId ~= "" then game.JobId else "none (execution task)")
add("workspace_children", #workspace:GetChildren())
add("workspace_descendants", count(workspace))

local floor = workspace:FindFirstChild("FallbackFloor")
local spawn = workspace:FindFirstChild("FallbackSpawn")
local hasFloor = floor ~= nil and floor:IsA("Part")
local hasSpawn = spawn ~= nil and spawn:IsA("SpawnLocation")
local floorOk = hasFloor
	and floor.Parent == workspace
	and floor.Anchored
	and floor.CanCollide
	and floor.Size.X >= 200
	and floor.Size.Y >= 2
	and floor.Size.Z >= 200
	and math.abs(floor.Position.Y + 1) <= 0.5
local spawnOk = hasSpawn
	and spawn.Parent == workspace
	and spawn.Anchored
	and spawn.Enabled
	and spawn.Neutral
	and spawn.Size.X >= 6
	and spawn.Size.Z >= 6
	and math.abs(spawn.Position.Y - 0.5) <= 0.51
local spawnsBefore = count_spawns()
add("fallback_floor", if hasFloor then "present" else "MISSING")
add("fallback_spawn", if hasSpawn then "present" else "MISSING")
add("spawn_locations_before_boot", spawnsBefore)
check("static FallbackFloor anchored/sized at y=-1", floorOk)
check("static FallbackSpawn enabled/neutral/flush at y=0.5", spawnOk)
check("at least one SpawnLocation before boot", spawnsBefore >= 1)

local replicated = game:GetService("ReplicatedStorage")
local shared = replicated:FindFirstChild("Shared")
add("shared_folder", if shared then "present" else "MISSING")
check("ReplicatedStorage.Shared", shared ~= nil)
if shared then
	attempt("shared_children", function()
		local names = {}
		for _, child in shared:GetChildren() do
			table.insert(names, child.Name .. ":" .. child.ClassName)
		end
		table.sort(names)
		return table.concat(names, ", ")
	end, false)
	attempt("mining_require", function()
		local Mining = require(shared:WaitForChild("Mining"))
		return string.format("ok (%d rarities)", #Mining.rarities())
	end)
	attempt("persistence_require", function()
		local Persistence = require(shared:WaitForChild("Persistence"))
		local names = {}
		for name in Persistence do
			table.insert(names, tostring(name))
		end
		table.sort(names)
		return "ok (" .. table.concat(names, ",") .. ")"
	end)
end

local server = game:GetService("ServerScriptService"):FindFirstChild("Server")
local main = server and server:FindFirstChild("Main")
local boot = server and server:FindFirstChild("Boot")
local pickaxeModule = server and server:FindFirstChild("Pickaxe")
local mainOk = main ~= nil and main:IsA("Script") and main.Enabled
local bootOk = boot ~= nil and boot:IsA("ModuleScript")
add("server_folder", if server then "present" else "MISSING")
add("main_script", if main then ("present, Enabled=" .. tostring(main.Enabled)) else "MISSING")
add("boot_module", if boot then ("present, " .. boot.ClassName) else "MISSING")
check("Main server script enabled", mainOk)
check("Boot ModuleScript", bootOk)

local client = game:GetService("StarterPlayer"):FindFirstChild("StarterPlayerScripts")
local clientFolder = client and client:FindFirstChild("Client")
local clientMain = clientFolder and clientFolder:FindFirstChild("Main")
add("client_script", if clientMain then "present" else "MISSING")
check("client HUD script", clientMain ~= nil)

local pickaxeFactoryOk = attempt("pickaxe_factory", function()
	assert(pickaxeModule and pickaxeModule:IsA("ModuleScript"), "Pickaxe module missing")
	local Pickaxe = require(pickaxeModule)
	local tool = Pickaxe.new()
	local handle = tool:FindFirstChild("Handle")
	local head = tool:FindFirstChild("Head")
	local weld = tool:FindFirstChildOfClass("WeldConstraint")
	local result = string.format(
		"Tool=%s handle=%s head=%s weld=%s grip=%s",
		tostring(tool:IsA("Tool")),
		tostring(handle ~= nil and handle:IsA("BasePart")),
		tostring(head ~= nil and head:IsA("BasePart")),
		tostring(weld ~= nil),
		tostring(tool.Grip ~= nil)
	)
	tool:Destroy()
	return result
end)
check("pickaxe Tool factory", pickaxeFactoryOk)

attempt("http_service", function()
	return "HttpEnabled=" .. tostring(game:GetService("HttpService").HttpEnabled)
end, false)
attempt("data_store", function()
	game:GetService("DataStoreService"):GetDataStore("HiddenGems_v1")
	return "GetDataStore ok"
end, false)

local worldBefore = workspace:FindFirstChild("HiddenGemsWorld")
add("hidden_gems_world_before_boot", if worldBefore then "present" else "MISSING")

if bootOk and boot then
	local ok, bootError = pcall(require, boot)
	add("boot_require", if ok then "ok" else ("ERROR: " .. tostring(bootError)))
	check("Boot runs without error", ok)
	task.wait(2)

	local world = workspace:FindFirstChild("HiddenGemsWorld")
	local worldDescendants = if world then count(world) else 0
	local veins = world and world:FindFirstChild("CrystalVein")
	local veinCount = 0
	if world then
		for _, item in world:GetDescendants() do
			if item:IsA("Model") and item.Name == "CrystalVein" then
				veinCount += 1
			end
		end
	end
	local shop = world and world:FindFirstChild("PickaxePad")
	local miner = world and world:FindFirstChild("MicaTheMiner")
	local minerHumanoid = miner and miner:FindFirstChildOfClass("Humanoid")
	local minerRoot = miner and miner:FindFirstChild("HumanoidRootPart")
	local spawnsAfter = count_spawns()
	local soundAssetsOk, soundAssets = pcall(function()
		return require(shared:FindFirstChild("SoundAssets"))
	end)
	local soundList: { Sound } = {}
	local soundCounts: { [string]: number } = {}
	if world then
		for _, item in world:GetDescendants() do
			if item:IsA("Sound") and item.SoundId ~= "" then
				table.insert(soundList, item)
				soundCounts[item.SoundId] = (soundCounts[item.SoundId] or 0) + 1
			end
		end
	end

	add("world_after_boot", if world then "present" else "MISSING")
	add("world_descendants_after_boot", worldDescendants)
	add("vein_count_after_boot", veinCount)
	add("spawns_after_boot", spawnsAfter)
	add("vein_sample", if veins then "present" else "MISSING")
	add("shop", if shop then "present" else "MISSING")
	add("miner", if miner then "present" else "MISSING")
	add("miner_humanoid", if minerHumanoid then "present" else "MISSING")
	add("miner_root", if minerRoot then "present" else "MISSING")
	add("sound_count_after_boot", #soundList)
	check("HiddenGemsWorld after boot", world ~= nil)
	check("world has geometry after boot", worldDescendants >= 10)
	check("six veins after boot", veinCount == 6)
	check("vein after boot", veins ~= nil)
	check("pickaxe pad after boot", shop ~= nil)
	check("Mica miner with Humanoid after boot", miner ~= nil and minerHumanoid ~= nil)
	check("Mica miner has a HumanoidRootPart", minerRoot ~= nil)
	check("at least one SpawnLocation after boot", spawnsAfter >= 1)
	check("sound asset table loads", soundAssetsOk and soundAssets ~= nil)

	local expectedCues = {
		{ name = "swing", cue = "PickaxeSwing", count = 6 },
		{ name = "impact", cue = "PickaxeImpact", count = 6 },
		{ name = "break", cue = "VeinBreak", count = 6 },
		{ name = "purchase", cue = "PadPurchase", count = 1 },
	}
	for _, expected in expectedCues do
		local path = if soundAssetsOk then soundAssets.cue(expected.cue).id else ""
		local actual = soundCounts[path] or 0
		add("sound_" .. expected.name, actual)
		check(string.format("%s cue has exactly %d instances", expected.name, expected.count), actual == expected.count)
	end
	check("exactly 19 positional sound instances", #soundList == 19)

	local preloadOk = pcall(function()
		game:GetService("ContentProvider"):PreloadAsync(soundList)
	end)
	local loaded = 0
	for _, item in soundList do
		if item.IsLoaded and item.TimeLength > 0 then
			loaded += 1
		end
	end
	add("sound_loaded", string.format("%d/%d", loaded, #soundList))
	check("every positional sound is loaded", preloadOk and loaded == #soundList)

	local discovery = Instance.new("Sound")
	discovery.SoundId = if soundAssetsOk then soundAssets.cue("Discovery").id else ""
	discovery.Parent = game:GetService("SoundService")
	pcall(function()
		game:GetService("ContentProvider"):PreloadAsync({ discovery })
	end)
	add("discovery_time_length", string.format("%.2f", discovery.TimeLength))
	check("client discovery cue loads", discovery.IsLoaded and discovery.TimeLength > 0)
	discovery:Destroy()

	if minerRoot then
		local startPosition = minerRoot.Position
		task.wait(4.8)
		local endPosition = minerRoot.Position
		local moved = (endPosition - startPosition).Magnitude
		add("miner_walk_delta", string.format("%.2f", moved))
		check("Mica walks in the live DataModel", moved >= 0.5)
	end
else
	add("boot_require", "skipped: Boot ModuleScript missing")
end

local ok = #failures == 0
add("ok", ok)
if not ok then
	add("failures", table.concat(failures, " | "))
end

local text = table.concat(report, "\n")
print(text)
return { ok = ok, failures = failures, report = text }
