-- Runs inside a Luau Execution task for the published place.
-- A task loads the real DataModel but does not auto-run the place's scripts. The place keeps
-- its startup in ServerScriptService.Server.Boot (a ModuleScript), so requiring that module
-- here runs the exact production boot: world, veins, shop, state wiring and all.

local report = {}
local function add(key: string, value: any)
	table.insert(report, string.format("%s=%s", key, tostring(value)))
end

local function attempt(label: string, fn: () -> any)
	local ok, result = pcall(fn)
	if ok then
		add(label, result)
	else
		add(label, "ERROR: " .. tostring(result))
	end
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
add("place_version", game.PlaceVersion)
add("job_id", if game.JobId ~= "" then game.JobId else "none (execution task)")
add("workspace_children", #workspace:GetChildren())
add("workspace_descendants", count(workspace))
add("fallback_floor", if workspace:FindFirstChild("FallbackFloor") then "present" else "MISSING")
add("fallback_spawn", if workspace:FindFirstChild("FallbackSpawn") then "present" else "MISSING")
add("spawn_locations", count_spawns())
add("hidden_gems_world", if workspace:FindFirstChild("HiddenGemsWorld") then "present" else "MISSING")

local replicated = game:GetService("ReplicatedStorage")
local shared = replicated:FindFirstChild("Shared")
add("shared_folder", if shared then "present" else "MISSING")
if shared then
	attempt("shared_children", function()
		local names = {}
		for _, child in shared:GetChildren() do
			table.insert(names, child.Name .. ":" .. child.ClassName)
		end
		table.sort(names)
		return table.concat(names, ", ")
	end)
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
add("server_folder", if server then "present" else "MISSING")
add("main_script", if main then ("present, Enabled=" .. tostring(main.Enabled)) else "MISSING")
add("boot_module", if boot then ("present, " .. boot.ClassName) else "MISSING")

local client = game:GetService("StarterPlayer"):FindFirstChild("StarterPlayerScripts")
local clientFolder = client and client:FindFirstChild("Client")
local clientMain = clientFolder and clientFolder:FindFirstChild("Main")
add("client_script", if clientMain then "present" else "MISSING")

attempt("http_service", function()
	return "HttpEnabled=" .. tostring(game:GetService("HttpService").HttpEnabled)
end)
attempt("data_store", function()
	game:GetService("DataStoreService"):GetDataStore("HiddenGems_v1")
	return "GetDataStore ok"
end)

if boot then
	local ok, bootError = pcall(require, boot)
	add("boot_require", if ok then "ok" else ("ERROR: " .. tostring(bootError)))
	task.wait(2)
	local world = workspace:FindFirstChild("HiddenGemsWorld")
	add("world_after_boot", if world then ("present (" .. count(world) .. " descendants)") else "MISSING")
	add("spawns_after_boot", count_spawns())
	local veins = world and world:FindFirstChild("CrystalVein")
	add("vein_sample", if veins then "present" else "MISSING")
	local shop = world and world:FindFirstChild("PickaxePad")
	add("shop", if shop then "present" else "MISSING")
else
	add("boot_require", "skipped: Boot module missing")
end

return table.concat(report, "\n")
