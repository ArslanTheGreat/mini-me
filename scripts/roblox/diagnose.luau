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
local skipped: { string } = {}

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

local function skip(label: string, reason: string)
	add("check", label .. "=SKIPPED (" .. reason .. ")")
	table.insert(skipped, label)
end

local function count(instance: Instance): number
	local total = 0
	for _ in instance:GetDescendants() do
		total += 1
	end
	return total
end

local function count_named(instance: Instance?, name: string): number
	if not instance then
		return 0
	end
	local total = 0
	for _, item in instance:GetDescendants() do
		if string.sub(item.Name, 1, #name) == name then
			total += 1
		end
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
local insertService = game:GetService("InsertService")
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
local clientStart = clientFolder and clientFolder:FindFirstChild("StartScreen")
add("client_script", if clientMain then "present" else "MISSING")
add("client_start_screen", if clientStart then "present" else "MISSING")
check("client HUD script", clientMain ~= nil)
check("client start screen module", clientStart ~= nil)
check("start screen data module", shared:FindFirstChild("StartScreenData") ~= nil)

local pickaxeFactoryOk = attempt("pickaxe_factory", function()
	assert(pickaxeModule and pickaxeModule:IsA("ModuleScript"), "Pickaxe module missing")
	local Pickaxe = require(pickaxeModule)
	local tool = Pickaxe.new()
	local handle = tool:FindFirstChild("Handle")
	local head = tool:FindFirstChild("Head")
	local weld = tool:FindFirstChildOfClass("WeldConstraint")
	local gripUp = tool.Grip.UpVector
	local gripTilt = math.deg(math.acos(math.clamp(gripUp.Y, -1, 1)))
	local result = string.format(
		"Tool=%s handle=%s head=%s weld=%s grip=%s tilt=%.1f",
		tostring(tool:IsA("Tool")),
		tostring(handle ~= nil and handle:IsA("BasePart")),
		tostring(head ~= nil and head:IsA("BasePart")),
		tostring(weld ~= nil),
		tostring(tool.Grip ~= nil),
		gripTilt
	)
	assert(gripTilt <= 30, string.format("pickaxe grip is %.1f degrees from vertical", gripTilt))
	tool:Destroy()
	return result
end)
check("pickaxe Tool factory", pickaxeFactoryOk)

local pickaxeMeshOk = attempt("pickaxe_mesh_factory", function()
	assert(pickaxeModule and pickaxeModule:IsA("ModuleScript"), "Pickaxe module missing")
	local Pickaxe = require(pickaxeModule)
	local SceneryAssets = require(shared:FindFirstChild("SceneryAssets"))
	local expectedPickaxeId = SceneryAssets.by_key("Pickaxe").assetId
	local template = insertService:LoadAsset(expectedPickaxeId)
	assert(template:IsA("Model"), "pickaxe asset did not load as a Model")
	local tool = Pickaxe.new(template)
	local handle = tool:FindFirstChild("Handle")
	local head = tool:FindFirstChild("Head", true)
	local meshWeld = tool:FindFirstChild("MeshWeld", true)
	local longest = if head and head:IsA("BasePart") then math.max(head.Size.X, math.max(head.Size.Y, head.Size.Z)) else 0
	local result = string.format(
		"MeshPickaxe=%s head=%s texture=%s size=%.2f weld=%s grip=%s",
		tostring(tool:GetAttribute("MeshPickaxe")),
		tostring(head ~= nil and head:IsA("MeshPart")),
		tostring(head ~= nil and head.TextureID ~= ""),
		longest,
		tostring(meshWeld ~= nil and meshWeld:IsA("WeldConstraint")),
		tostring(tool.Grip ~= nil)
	)
	assert(tool:GetAttribute("MeshPickaxe") == true, "pickaxe did not take the mesh path")
	assert(head ~= nil and head:IsA("MeshPart"), "pickaxe head is not a MeshPart")
	assert(head.TextureID ~= "", "pickaxe mesh has no texture")
	assert(math.abs(longest - Pickaxe.MODEL_LENGTH) <= 0.05, "pickaxe mesh is not MODEL_LENGTH studs")
	assert(meshWeld ~= nil and meshWeld:IsA("WeldConstraint"), "pickaxe mesh is not welded")
	assert(meshWeld.Part0 == handle and meshWeld.Part1 == head, "pickaxe mesh weld does not connect handle to head")
	tool:Destroy()
	template:Destroy()
	return result
end)
check("pickaxe uses the uploaded textured mesh", pickaxeMeshOk)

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
	local veinPositions: { Vector3 } = {}
	if world then
		for _, item in world:GetDescendants() do
			if item:IsA("Model") and item.Name == "CrystalVein" then
				veinCount += 1
				table.insert(veinPositions, item:GetPivot().Position)
			end
		end
	end
	local shop = world and world:FindFirstChild("PickaxePad")

	-- World Atlas evidence: three territory folders, five gates, 50 veins, three pads,
	-- two extra respawn points and the nine-biome surface wilds. Every number here
	-- comes from the built DataModel.
	local hollow = world and world:FindFirstChild("HollowLanterns")
	local meridian = world and world:FindFirstChild("LostMeridian")
	local atlasVeinCount = 0
	local hollowVeinBars = 0
	local meridianVeinBars = 0
	if hollow then
		for _, item in hollow:GetDescendants() do
			if item:IsA("Model") and item.Name == "CrystalVein" then
				atlasVeinCount += 1
			elseif item:IsA("BillboardGui") and item.Name == "VeinStatus" then
				hollowVeinBars += 1
			end
		end
	end
	if meridian then
		for _, item in meridian:GetDescendants() do
			if item:IsA("Model") and item.Name == "CrystalVein" then
				atlasVeinCount += 1
			elseif item:IsA("BillboardGui") and item.Name == "VeinStatus" then
				meridianVeinBars += 1
			end
		end
	end
	local gates = world and world:FindFirstChild("ExpeditionGates")
	local gateModels = 0
	local gatePrompts = 0
	local gateSigns = 0
	local gateDestinations: { [string]: boolean } = {}
	if gates then
		for _, item in gates:GetChildren() do
			if item:IsA("Model") then
				gateModels += 1
				local destination = item:GetAttribute("Destination")
				if typeof(destination) == "string" then
					gateDestinations[destination] = true
				end
				if item:FindFirstChild("GateSign", true) then
					gateSigns += 1
				end
				for _, descendant in item:GetDescendants() do
					if descendant:IsA("ProximityPrompt") then
						gatePrompts += 1
					end
				end
			end
		end
	end
	local atlasSpawnCount = 0
	local atlasSpawnDisabled = 0
	local atlasSpawns = world and world:FindFirstChild("AtlasSpawns")
	if atlasSpawns then
		for _, item in atlasSpawns:GetChildren() do
			if item:IsA("SpawnLocation") and typeof(item:GetAttribute("TerritoryId")) == "string" then
				atlasSpawnCount += 1
				if not item.Enabled then
					atlasSpawnDisabled += 1
				end
			end
		end
	end
	local enabledSpawnCount = 0
	for _, item in workspace:GetDescendants() do
		if item:IsA("SpawnLocation") and item.Enabled then
			enabledSpawnCount += 1
		end
	end
	local upgradePads = 0
	if world then
		for _, item in world:GetChildren() do
			if item:IsA("Model") and item.Name == "PickaxePad" then
				upgradePads += 1
			end
		end
	end
	local hollowLandmark = hollow and hollow:FindFirstChild("HangingLanterns")
	local hollowPool = hollow and hollow:FindFirstChild("StillPool")
	local hollowCeiling = hollow and hollow:FindFirstChild("CavernCeiling", true)
	local meridianDoor = meridian and meridian:FindFirstChild("SealedDoor", true)
	local meridianBridge = meridian and meridian:FindFirstChild("BridgeDeck", true)
	local meridianStairs = meridian and meridian:FindFirstChild("ShaftStairs")
	local meridianStairParts = 0
	local southStairTop = false
	local northStairTop = false
	local northStairLanding = false
	if meridianStairs then
		for _, item in meridianStairs:GetDescendants() do
			if item:IsA("BasePart") then
				meridianStairParts += 1
				if item.Name == "SouthStair_11" then
					southStairTop = true
				elseif item.Name == "NorthStair_12" then
					northStairTop = true
				elseif item.Name == "NorthStairLanding" then
					northStairLanding = true
				end
			end
		end
	end
	local meridianHazard = meridian and meridian:GetAttribute("HazardY")
	local overlookBackWest = meridian and meridian:FindFirstChild("OverlookRailBackWest", true)
	local overlookBackEast = meridian and meridian:FindFirstChild("OverlookRailBackEast", true)
	local overlookBackFull = meridian and meridian:FindFirstChild("OverlookRailBack", true)
	local hollowSolid = 0
	if hollow then
		for _, item in hollow:GetDescendants() do
			if item:IsA("BasePart") and item.CanCollide then
				hollowSolid += 1
			end
		end
	end
	local meridianSolid = 0
	if meridian then
		for _, item in meridian:GetDescendants() do
			if item:IsA("BasePart") and item.CanCollide then
				meridianSolid += 1
			end
		end
	end

	local crew = world and world:FindFirstChild("MineCrew")
	local mica = crew and crew:FindFirstChild("MicaTheMiner")
	local micaRoot = mica and mica:FindFirstChild("HumanoidRootPart")
	local crewModels = 0
	local crewHumanoids = 0
	local crewAnimators = 0
	local crewAnimations = 0
	local crewLoadedTracks = 0
	local crewNameplates = 0
	local crewHeldPickaxes = 0
	local crewHeldLanterns = 0
	local crewAnchoredRoots = 0
	local crewNames: { string } = {}
	if crew then
		for _, item in crew:GetChildren() do
			if item:IsA("Model") then
				crewModels += 1
				table.insert(crewNames, item.Name)
				local humanoid = item:FindFirstChildOfClass("Humanoid")
				if humanoid then
					crewHumanoids += 1
					if humanoid:FindFirstChildOfClass("Animator") then
						crewAnimators += 1
					end
				end
				local trackCount = item:GetAttribute("AnimationTracks")
				if typeof(trackCount) == "number" then
					crewLoadedTracks += trackCount
				end
				if item:FindFirstChild("CrewTag", true) then
					crewNameplates += 1
				end
				if item:FindFirstChild("HeldPickaxe", true) then
					crewHeldPickaxes += 1
				end
				if item:FindFirstChild("HeldLantern", true) then
					crewHeldLanterns += 1
				end
				local root = item:FindFirstChild("HumanoidRootPart")
				if root and root:IsA("BasePart") and root.Anchored then
					crewAnchoredRoots += 1
				end
				for _, descendant in item:GetDescendants() do
					if descendant:IsA("Animation") then
						crewAnimations += 1
					end
				end
			end
		end
	end
	table.sort(crewNames)
	local crewNameList = table.concat(crewNames, ", ")

	local quarry = world and world:FindFirstChild("Quarry")
	local tunnel = quarry and quarry:FindFirstChild("Tunnel")
	local gate = tunnel and tunnel:FindFirstChild("MineGate")
	local boundary = quarry and quarry:FindFirstChild("Boundary")
	local wilds = world and world:FindFirstChild("VerdantWilds")
	local wildsVeins = 0
	local wildsVeinBars = 0
	local wildsBiomeSigns = 0
	if wilds then
		for _, item in wilds:GetDescendants() do
			if item:IsA("Model") and item.Name == "CrystalVein" then
				wildsVeins += 1
			elseif item:IsA("BillboardGui") and string.find(item.Name, "SignLabel") then
				wildsBiomeSigns += 1
			elseif item:IsA("BillboardGui") and item.Name == "VeinStatus" then
				wildsVeinBars += 1
			end
		end
	end
	local wildsGate = wilds and (wilds:FindFirstChild("WayfarersGate", true) or wilds:FindFirstChild("WildsGate", true))
	local wildsCairn = wilds and wilds:FindFirstChild("WayfarersCairn", true)
	-- v57 mounts seven 860-stud island folders and a separate sky island. The old
	-- connected frontier's edge cliffs and trail rectangles no longer exist.
	local islandFolders = 0
	local landIslands = 0
	local skyIsland: Instance? = nil
	if wilds then
		for _, item in wilds:GetChildren() do
			if item:IsA("Folder") and string.find(item.Name, "^Island_") then
				islandFolders += 1
				if item.Name == "Island_sky" then
					skyIsland = item
				else
					landIslands += 1
				end
			end
		end
	end
	local headlandCount = 0
	local skerryCount = 0
	local beachCollide = 0
	local lakeWater = nil
	local skyRadius = nil
	if wilds then
		for _, islandFolder in wilds:GetChildren() do
			if islandFolder:IsA("Folder") and string.find(islandFolder.Name, "^Island_") then
				if islandFolder.Name == "Island_sky" then
					skyRadius = islandFolder:GetAttribute("Radius")
				end
				for _, item in islandFolder:GetDescendants() do
					if item:IsA("BasePart") then
						if string.find(item.Name, "_Headland_") then
							headlandCount += 1
						elseif string.find(item.Name, "_Skerry_") then
							skerryCount += 1
						elseif string.find(item.Name, "_Beach$") and item.CanCollide then
							beachCollide += 1
						elseif item.Name == "LakeWater" then
							lakeWater = item
						end
					end
				end
			end
		end
	end
	local islandCount = if wilds then tonumber(wilds:GetAttribute("IslandCount")) else nil
	local oceanSurface = if wilds then tonumber(wilds:GetAttribute("OceanSurface")) else nil
	local skyTop = if wilds then tonumber(wilds:GetAttribute("SkyTop")) else nil
	local worldSize = if wilds then tonumber(wilds:GetAttribute("WorldSize")) else nil
	local dockCount = if wilds then tonumber(wilds:GetAttribute("DockCount")) else nil
	local outpostCount = if wilds then tonumber(wilds:GetAttribute("OutpostCount")) else nil
	local oceanWaterVoxels = 0
	local terrain = workspace:FindFirstChildOfClass("Terrain")
	if terrain then
		pcall(function()
			local region = Region3.new(Vector3.new(-24, -12, -24), Vector3.new(24, -2, 24)):ExpandToGrid(4)
			local materials = terrain:ReadVoxels(region, 4)
			for x = 1, #materials do
				for y = 1, #materials[x] do
					for z = 1, #materials[x][y] do
						if materials[x][y][z] == Enum.Material.Water then
							oceanWaterVoxels += 1
						end
					end
				end
			end
		end)
	end
	local reefDome = if world then world:FindFirstChild("ReefDome", true) else nil
	local reefBoardwalk = if world then world:FindFirstChild("ReefBoardwalk", true) else nil
	local garage = world and world:FindFirstChild("WildsGarage", true)
	local garagePrompts = 0
	if garage then
		for _, item in garage:GetDescendants() do
			if item:IsA("ProximityPrompt") then
				garagePrompts += 1
			end
		end
	end
	local vehiclesOk, vehicles = pcall(function()
		return require(shared:FindFirstChild("Vehicles"))
	end)
	local vehicleCount = if vehiclesOk and vehicles then #vehicles.list() else 0
	local ferry = if vehiclesOk and vehicles then vehicles.by_id("ferry") else nil
	local skyMachine = if vehiclesOk and vehicles then vehicles.by_id("sky") else nil
	local originalAssetsOk, originalAssets = pcall(function()
		return require(shared:FindFirstChild("OriginalAssets"))
	end)
	local originalFerry = if originalAssetsOk and originalAssets then originalAssets.by_key("Tideferry") else nil
	local ferryMeshParts = 0
	local ferryMeshSize = "MISSING"
	local ferryMeshOk = false
	if originalFerry and originalFerry.assetId > 0 then
		local loadOk, template = pcall(function()
			return insertService:LoadAsset(originalFerry.assetId)
		end)
		if loadOk and template and template:IsA("Model") then
			for _, item in template:GetDescendants() do
				if item:IsA("MeshPart") then
					ferryMeshParts += 1
				end
			end
			local extents = template:GetExtentsSize()
			ferryMeshSize = string.format("%.2f×%.2f×%.2f", extents.X, extents.Y, extents.Z)
			ferryMeshOk = ferryMeshParts >= 1
		end
	end
	local garageFerryAssetId = if garage then garage:GetAttribute("TideferryAssetId") else 0
	local garageFerryLoaded = garage ~= nil and garage:GetAttribute("TideferryMeshLoaded") == true
	local ferryProbeOk = false
	local ferryProbeParts = 0
	local ferryProbeWelds = 0
	local ferryProbeHidden = false
	local ferryProbeCollisionFree = false
	local ferryProbeError = "not run"
	local probeOk, probeResult = pcall(function()
		local vehicleBayModule = server and server:FindFirstChild("VehicleBay")
		assert(vehicleBayModule and vehicleBayModule:IsA("ModuleScript"), "VehicleBay module missing")
		local VehicleBay = require(vehicleBayModule)
		local probe = VehicleBay.inspect_build("ferry", Vector3.new(0, 500, 0))
		assert(probe and probe:IsA("Model"), "inspection ferry did not build")
		local mesh = probe:FindFirstChild("TideferryMesh")
		assert(mesh and mesh:IsA("Model"), "inspection ferry has no TideferryMesh")
		for _, item in mesh:GetDescendants() do
			if item:IsA("MeshPart") then
				ferryProbeParts += 1
				if not item.CanCollide and not item.CanQuery and not item.CanTouch then
					ferryProbeCollisionFree = true
				else
					ferryProbeCollisionFree = false
				end
			end
		end
		for _, item in mesh:GetDescendants() do
			if item:IsA("WeldConstraint") and item.Part0 == probe.PrimaryPart then
				ferryProbeWelds += 1
			end
		end
		local fallbackNames: { [string]: boolean } = {
			FerryHull = true,
			FerryBow = true,
			FerryPontoon = true,
			FerryCanopy = true,
			FerryMast = true,
			FerrySail = true,
			FerryJib = true,
			FerryPennant = true,
			FerryCargo_1 = true,
			FerryCargo_2 = true,
		}
		local fallbackCount = 0
		local seenFallbackNames: { [string]: boolean } = {}
		local allFallbackHidden = true
		for _, item in probe:GetDescendants() do
			if item:IsA("BasePart") and fallbackNames[item.Name] then
				fallbackCount += 1
				seenFallbackNames[item.Name] = true
				if item.Transparency < 0.999 then
					allFallbackHidden = false
				end
			end
		end
		local seenCount = 0
		for _ in seenFallbackNames do
			seenCount += 1
		end
		-- Two pontoons and two cargo crates share names, so 11 parts cover the 10-name table.
		ferryProbeHidden = fallbackCount == 11 and seenCount == 10 and allFallbackHidden
		ferryProbeOk = ferryProbeParts == 13 and ferryProbeWelds == 13 and ferryProbeHidden and ferryProbeCollisionFree
		probe:Destroy()
		return string.format("%d parts, %d welds, hidden=%s", ferryProbeParts, ferryProbeWelds, tostring(ferryProbeHidden))
	end)
	if not probeOk then
		ferryProbeError = tostring(probeResult)
	end
local meadowHerd = count_named(wilds, "MeadowGrazer")
local veinOutcrops = count_named(wilds, "Outcrop_")
local groundDetail = count_named(wilds, "GroundDetail")
local seafloorTiles = 0
local seafloorReach = 0
if wilds then
	for _, item in wilds:GetDescendants() do
		if item:IsA("BasePart") and string.sub(item.Name, 1, 9) == "Seafloor_" then
			seafloorTiles += 1
			seafloorReach = math.max(seafloorReach, math.abs(item.Position.X) + item.Size.X * 0.5, math.abs(item.Position.Z) + item.Size.Z * 0.5)
		end
	end
end
	local edgeCliffs = wilds and wilds:FindFirstChild("EdgeCliffs")
	local edgeCliffParts = 0
	if edgeCliffs then
		for _, item in edgeCliffs:GetDescendants() do
			if item:IsA("BasePart") and item.CanCollide then
				edgeCliffParts += 1
			end
		end
	end
	local trails = wilds and wilds:FindFirstChild("Trails")
	local trailParts = if trails then #trails:GetChildren() else 0
	local lighting = game:GetService("Lighting")
	local runService = game:GetService("RunService")
	local bootClock = lighting.ClockTime
	local bootBrightness = lighting.Brightness
	local rawDayPhase = lighting:GetAttribute("DayPhase")
	local dayPhase = if typeof(rawDayPhase) == "number" then rawDayPhase else nil
	local atmosphere = lighting:FindFirstChildOfClass("Atmosphere")
	local cycleAdvance = 0
	local serverRunning = runService:IsRunning()
	if serverRunning then
		local cycleBefore = lighting.ClockTime
		task.wait(2.4)
		cycleAdvance = (lighting.ClockTime - cycleBefore) % 24
	end

	local boundaryParts = 0
	local boundaryTransparent = 0
	local boundaryCollidable = 0
	local boundaryAnchored = 0
	if boundary then
		for _, item in boundary:GetChildren() do
			if item:IsA("BasePart") then
				boundaryParts += 1
				if item.Transparency >= 0.999 then
					boundaryTransparent += 1
				end
				if item.CanCollide then
					boundaryCollidable += 1
				end
				if item.Anchored then
					boundaryAnchored += 1
				end
			end
		end
	end
	local gateOpening = 0
	if boundary then
		for _, item in boundary:GetChildren() do
			if item:IsA("BasePart") and item.Name:find("NorthBoundary") then
				local inner = math.abs(item.Position.X) - item.Size.X / 2
				local width = inner * 2
				if gateOpening == 0 or width < gateOpening then
					gateOpening = width
				end
			end
		end
	end
	local mapModels = 0
	local mapTextured = 0
	local mapAnchored = 0
	local mapPrompts = 0
	local mapFires = 0
	local forestModels = 0
	local forestOutside = 0
	local forestCliffOverlaps = 0
	local solidWalls = 0
	local solidBraces = 0
	local canopySolid = false
	local veinBars = 0
	local fullVeins = 0
	local cliffBoxes = {}
	local mapIds: { [number]: boolean } = {}
	if quarry then
		for _, item in quarry:GetDescendants() do
			if item:IsA("BasePart") and item.Name:match("^Cliff_") then
				-- Cliffs are rotated on Y; expand their box to the yaw-only AABB.
				local yaw = math.rad(item.Orientation.Y)
				local halfX = (
					math.abs(math.cos(yaw)) * item.Size.X / 2
					+ math.abs(math.sin(yaw)) * item.Size.Z / 2
				)
				local halfZ = (
					math.abs(math.sin(yaw)) * item.Size.X / 2
					+ math.abs(math.cos(yaw)) * item.Size.Z / 2
				)
				table.insert(cliffBoxes, { x = item.Position.X, z = item.Position.Z, hx = halfX, hz = halfZ })
			end
		end
		for _, item in quarry:GetDescendants() do
			if item:IsA("ProximityPrompt") then
				mapPrompts += 1
			elseif item:IsA("Fire") then
				mapFires += 1
			end
		end
		for _, item in quarry:GetDescendants() do
			if item:IsA("Model") and item:GetAttribute("SceneryKey") ~= nil then
				mapModels += 1
				local sceneryKey = item:GetAttribute("SceneryKey")
				if typeof(sceneryKey) == "string" and sceneryKey:sub(1, 6) == "Forest" then
					forestModels += 1
					local forestCFrame, forestSize = item:GetBoundingBox()
					if math.abs(forestCFrame.X) > 42 or forestCFrame.Z < -44 or forestCFrame.Z > 36 then
						forestOutside += 1
					end
					for _, cliffBounds in cliffBoxes do
						if
							math.abs(forestCFrame.X - cliffBounds.x) < forestSize.X / 2 + cliffBounds.hx
							and math.abs(forestCFrame.Z - cliffBounds.z) < forestSize.Z / 2 + cliffBounds.hz
						then
							forestCliffOverlaps += 1
							break
						end
					end
				end
				local mesh = item:FindFirstChildWhichIsA("MeshPart", true)
				if mesh and mesh.TextureID ~= "" then
					mapTextured += 1
				end
				local anchored = true
				for _, descendant in item:GetDescendants() do
					if descendant:IsA("BasePart") and not descendant.Anchored then
						anchored = false
					end
				end
				if anchored then
					mapAnchored += 1
				end
				local assetId = item:GetAttribute("KayKitAssetId")
				if typeof(assetId) == "number" then
					mapIds[assetId] = true
				end
			end
		end
	end
	local uniqueMapIds = 0
	for _ in mapIds do
		uniqueMapIds += 1
	end
	local spawnsAfter = count_spawns()
	local propAssetsOk, propAssets = pcall(function()
		return require(shared:FindFirstChild("PropAssets"))
	end)
	local caveProps = world and world:FindFirstChild("CaveProps")
	local propModels = 0
	local propMeshes = 0
	local propTextured = 0
	local propAnchored = 0
	local propCollidable = 0
	local propPrompts = 0
	local propTagged = 0
	local propSizeOk = 0
	local propGrounded = 0
	local propPositions: { [string]: boolean } = {}
	local propVeinClearanceMin = math.huge
	local propIds: { [number]: boolean } = {}
	local propSizeSample = "none"
	if caveProps then
		for _, item in caveProps:GetDescendants() do
			if item:IsA("ProximityPrompt") then
				propPrompts += 1
			end
		end
		for _, item in caveProps:GetChildren() do
			if item:IsA("Model") then
				propModels += 1
				local mesh = item:FindFirstChildWhichIsA("MeshPart", true)
				if mesh then
					propMeshes += 1
					if mesh.TextureID ~= "" then
						propTextured += 1
					end
				end
				local anchored = true
				for _, descendant in item:GetDescendants() do
					if descendant:IsA("BasePart") then
						if not descendant.Anchored then
							anchored = false
						end
						if descendant.CanCollide then
							propCollidable += 1
						end
					end
				end
				if anchored then
					propAnchored += 1
				end
				local assetId = item:GetAttribute("KayKitAssetId")
				if typeof(assetId) == "number" then
					propTagged += 1
					propIds[assetId] = true
				end
				local size = item:GetExtentsSize()
				local longest = math.max(size.X, size.Y, size.Z)
				if longest >= 1.4 and longest <= 5.2 then
					propSizeOk += 1
				end
				if propModels == 1 then
					propSizeSample = string.format("%.2f x %.2f x %.2f", size.X, size.Y, size.Z)
				end

				local bounds = item:GetBoundingBox()
				local bottom = bounds.Y - size.Y / 2
				if math.abs(bottom) <= 0.01 then
					propGrounded += 1
				end
				local pivot = item:GetPivot().Position
				propPositions[string.format("%.1f:%.1f", pivot.X, pivot.Z)] = true
				for _, veinPosition in veinPositions do
					propVeinClearanceMin = math.min(propVeinClearanceMin, (pivot - veinPosition).Magnitude)
				end
			end
		end
	end
	local uniquePropIds = 0
	for _ in propIds do
		uniquePropIds += 1
	end
	local uniquePropPositions = 0
	for _ in propPositions do
		uniquePropPositions += 1
	end
	if propVeinClearanceMin == math.huge then
		propVeinClearanceMin = 0
	end

	-- The crew must stand on the modular pavement and must not be embedded in a cave
	-- prop. These are runtime checks because both pieces are assembled during boot.
	local floorFolder = quarry and quarry:FindFirstChild("Floor")
	local function paved_at(position: Vector3): boolean
		if not floorFolder then
			return false
		end
		for _, tile in floorFolder:GetChildren() do
			if tile:IsA("Model") and tile.Name:match("^QuarryTile_") then
				local bounds, size = tile:GetBoundingBox()
				if math.abs(position.X - bounds.X) <= size.X / 2 + 0.35
					and math.abs(position.Z - bounds.Z) <= size.Z / 2 + 0.35
					then
					return true
				end
			end
		end
		return false
	end
	local camp = quarry and quarry:FindFirstChild("Camp")
	local crewPaved = 0
	local crewPropOverlaps = 0
	local crewCampOverlaps = 0
	if crew then
		for _, item in crew:GetChildren() do
			if item:IsA("Model") then
				local root = item:FindFirstChild("HumanoidRootPart")
				if root and root:IsA("BasePart") then
					if paved_at(root.Position) then
						crewPaved += 1
					end
					if camp then
						for _, solid in camp:GetDescendants() do
							if solid:IsA("BasePart") and solid.CanCollide then
								local bounds, size = solid.Position, solid.Size
								if math.abs(root.Position.X - bounds.X) <= size.X / 2 + 0.8
									and math.abs(root.Position.Z - bounds.Z) <= size.Z / 2 + 0.8
									then
									crewCampOverlaps += 1
									break
								end
							end
						end
					end
					if caveProps then
						for _, prop in caveProps:GetChildren() do
							if prop:IsA("Model") then
								local bounds, size = prop:GetBoundingBox()
								if math.abs(root.Position.X - bounds.X) <= size.X / 2 + 0.8
									and math.abs(root.Position.Z - bounds.Z) <= size.Z / 2 + 0.8
									then
									crewPropOverlaps += 1
									break
								end
							end
						end
					end
				end
			end
		end
	end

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
	local buildVersion = if world then tonumber(world:GetAttribute("BuildVersion")) else nil
	local configsOk, configs = pcall(function()
		return require(shared:FindFirstChild("Configs"))
	end)
	local expectedBuild = if configsOk and type(configs) == "table" then tonumber(configs.buildVersion) else nil
	add("build_version", buildVersion or 0)
	add("expected_build_version", expectedBuild or 0)
	add("place_version", game.PlaceVersion)
	-- BuildVersion is the game build, not the Open Cloud upload counter, which increments on
	-- every publish. v56+ carries Configs.buildVersion; the older live v52 place predates that
	-- module, so keep an explicit legacy assertion only for that case.
	if expectedBuild then
		check("build version attribute matches Configs", buildVersion == expectedBuild)
	else
		check("legacy build version attribute is 52", buildVersion == 52)
	end
	add("vein_count_after_boot", veinCount)
	local descentFolder = world and world:FindFirstChild("EndlessDescent")
	add("descent_floors", world and world:GetAttribute("DescentFloors"))
	add("descent_depth", world and world:GetAttribute("DescentDepth"))
	add("descent_vein_count", world and world:GetAttribute("DescentVeinCount"))
	add("descent_blocks", world and world:GetAttribute("DescentBlocks"))
	add("descent_dry", descentFolder and descentFolder:GetAttribute("Dry"))
	add("spawns_after_boot", spawnsAfter)
	add("atlas_vein_count", atlasVeinCount)
	add("atlas_gate_models", gateModels)
	add("atlas_gate_prompts", gatePrompts)
	add("atlas_gate_signs", gateSigns)
	add("atlas_spawn_locations", atlasSpawnCount)
	add("atlas_spawn_locations_disabled", atlasSpawnDisabled)
	add("enabled_spawn_locations", enabledSpawnCount)
	add("atlas_upgrade_pads", upgradePads)
	add("hollow_vein_bars", hollowVeinBars)
	add("meridian_vein_bars", meridianVeinBars)
	add("hollow_solid_parts", hollowSolid)
	add("meridian_solid_parts", meridianSolid)
	add("vein_sample", if veins then "present" else "MISSING")
	add("shop", if shop then "present" else "MISSING")
	add("crew_folder", if crew then "present" else "MISSING")
	add("crew_count", crewModels)
	add("crew_names", crewNameList)
	add("crew_humanoids", crewHumanoids)
	add("crew_animators", crewAnimators)
	add("crew_animation_assets", crewAnimations)
	add("crew_loaded_tracks", crewLoadedTracks)
	add("crew_nameplates", crewNameplates)
	add("crew_held_pickaxes", crewHeldPickaxes)
	add("crew_held_lanterns", crewHeldLanterns)
	add("crew_anchored_roots", crewAnchoredRoots)
	add("quarry_folder", if quarry then "present" else "MISSING")
	add("quarry_mesh_models", mapModels)
	add("quarry_textured_meshes", mapTextured)
	add("quarry_anchored_meshes", mapAnchored)
	add("quarry_unique_asset_ids", uniqueMapIds)
	add("quarry_prompts", mapPrompts)
	add("quarry_fire_effects", mapFires)
	add("quarry_tunnel", if tunnel then "present" else "MISSING")
	add("quarry_gate", if gate then "present" else "MISSING")
	local wallsFolder = world and world:FindFirstChild("Walls", true)
	if wallsFolder then
		for _, item in wallsFolder:GetDescendants() do
			if item:IsA("BasePart") and item.CanCollide then
				solidWalls += 1
			end
		end
	end
	local tunnelFolder = world and world:FindFirstChild("Tunnel", true)
	if tunnelFolder then
		for _, item in tunnelFolder:GetChildren() do
			if item:IsA("Model") and string.find(item.Name, "TunnelBrace") then
				for _, part in item:GetDescendants() do
					if part:IsA("BasePart") and part.CanCollide then
						solidBraces += 1
					end
				end
			end
		end
	end
	local canopy = world and world:FindFirstChild("Canopy", true)
	if canopy and canopy:IsA("BasePart") then
		canopySolid = canopy.CanCollide
	end
	if world then
		for _, item in world:GetDescendants() do
			if item:IsA("BillboardGui") and item.Name == "VeinStatus" then
				veinBars += 1
			elseif item:IsA("BasePart") and item.Name == "Core" then
				if item:GetAttribute("HitsRemaining") ~= nil then
					fullVeins += 1
				end
			end
		end
	end
	local quarryVeinBars = 0
	local quarryFullVeins = 0
	if world then
		for _, item in world:GetDescendants() do
			if item:IsA("BillboardGui") and item.Name == "VeinStatus" then
				local veinModel = item.Parent
				while veinModel and not veinModel:IsA("Model") do
					veinModel = veinModel.Parent
				end
				if veinModel and veinModel:GetAttribute("TerritoryId") == "quarry" then
					quarryVeinBars += 1
				end
			elseif item:IsA("BasePart") and item.Name == "Core" and item:GetAttribute("TerritoryId") == "quarry" then
				if item:GetAttribute("HitsRemaining") ~= nil then
					quarryFullVeins += 1
				end
			end
		end
	end
	add("quarry_solid_walls", solidWalls)
	add("quarry_solid_braces", solidBraces)
	add("quarry_canopy_solid", tostring(canopySolid))
	add("vein_bars", veinBars)
	add("full_veins", fullVeins)
	add("quarry_vein_bars", quarryVeinBars)
	add("quarry_full_veins", quarryFullVeins)
	add("meridian_stair_parts", meridianStairParts)
	add("meridian_south_stair_top", tostring(southStairTop))
	add("meridian_north_stair_top", tostring(northStairTop))
	add("meridian_north_stair_landing", tostring(northStairLanding))
	add("meridian_hazard_y", tostring(meridianHazard))
	add("meridian_overlook_entrance_open", tostring(overlookBackWest ~= nil and overlookBackEast ~= nil and overlookBackFull == nil))
	add("quarry_forest_models", forestModels)
	add("quarry_forest_outside", forestOutside)
	add("quarry_forest_cliff_overlaps", forestCliffOverlaps)
	add("wilds_folder", if wilds then "present" else "MISSING")
	add("wilds_veins", wildsVeins)
	add("wilds_vein_bars", wildsVeinBars)
	add("wilds_biome_signs", wildsBiomeSigns)
	add("wilds_biomes_attribute", if world then tostring(world:GetAttribute("WildsBiomes")) else "MISSING")
	add("wilds_vein_attribute", if world then tostring(world:GetAttribute("WildsVeinCount")) else "MISSING")
	add("wilds_gate", if wildsGate then "present" else "MISSING")
	add("wilds_cairn", if wildsCairn then "present" else "MISSING")
	add("wilds_island_folders", islandFolders)
	add("wilds_land_islands", landIslands)
	add("wilds_sky_island", if skyIsland then "present" else "MISSING")
	add("wilds_island_count_attribute", islandCount or 0)
	add("wilds_headland_count", headlandCount)
	add("wilds_skerry_count", skerryCount)
	add("wilds_walkable_beaches", beachCollide)
	add("wilds_lake_water_y", if lakeWater then string.format("%.2f", lakeWater.Position.Y) else "MISSING")
	add("wilds_sky_radius", skyRadius or 0)
	add("reef_boardwalk", if reefBoardwalk then "present" else "MISSING")
	add("reef_dome", if reefDome then "present" else "MISSING")
	add("wilds_ocean_surface", oceanSurface or 0)
	add("wilds_sky_top", skyTop or 0)
	add("wilds_world_size", worldSize or 0)
	add("wilds_docks", dockCount or 0)
	add("wilds_outposts", outpostCount or 0)
	add("ocean_water_voxels", oceanWaterVoxels)
	add("wilds_garage_prompts", garagePrompts)
	add("vehicle_spec_count", vehicleCount)
	add("ferry_mode", if ferry then ferry.mode else "MISSING")
	add("ferry_seats", if ferry then ferry.seats else 0)
	add("ferry_original_asset_id", if originalFerry then originalFerry.assetId else 0)
	add("ferry_original_mesh_parts", ferryMeshParts)
	add("ferry_original_mesh_size", ferryMeshSize)
	add("ferry_original_garage_id", garageFerryAssetId)
	add("ferry_original_garage_loaded", tostring(garageFerryLoaded))
	add("ferry_probe_parts", ferryProbeParts)
	add("ferry_probe_welds", ferryProbeWelds)
	add("ferry_probe_hidden_fallback", tostring(ferryProbeHidden))
	add("ferry_probe_collision_free", tostring(ferryProbeCollisionFree))
	add("ferry_probe_error", ferryProbeError)
	add("sky_cruise", if skyMachine then skyMachine.cruiseY else 0)
	add("meadow_herd", meadowHerd)
	add("vein_outcrops", veinOutcrops)
	add("ground_detail", groundDetail)
	add("seafloor_tiles", seafloorTiles)
	add("seafloor_reach", string.format("%.0f", seafloorReach))
	add("wilds_edge_cliffs", edgeCliffParts)
	add("wilds_trail_segments", trailParts)
	add("run_service_running", tostring(serverRunning))
	add("day_cycle_clock_advance", string.format("%.4f", cycleAdvance))
	add("boot_clock_time", string.format("%.2f", bootClock))
	add("boot_brightness", string.format("%.2f", bootBrightness))
	add("day_phase", if dayPhase then string.format("%.3f", dayPhase) else "MISSING")
	add("atmosphere_density", if atmosphere then string.format("%.2f", atmosphere.Density) else "MISSING")
	add("fog_end", string.format("%.1f", lighting.FogEnd))
	add("boundary_parts", boundaryParts)
	add("boundary_transparent", boundaryTransparent)
	add("boundary_collidable", boundaryCollidable)
	add("boundary_anchored", boundaryAnchored)
	add("gate_opening", string.format("%.2f", gateOpening))
	add("crew_paved", crewPaved)
	add("crew_prop_overlaps", crewPropOverlaps)
	add("crew_camp_overlaps", crewCampOverlaps)
	add("sound_count_after_boot", #soundList)
	local bloom = lighting:FindFirstChildOfClass("BloomEffect")
	local grade = lighting:FindFirstChildOfClass("ColorCorrectionEffect")
	local rays = lighting:FindFirstChildOfClass("SunRaysEffect")
	local dof = lighting:FindFirstChildOfClass("DepthOfFieldEffect")
	local clouds = terrain and terrain:FindFirstChildOfClass("Clouds")
	add("presentation_bloom", if bloom then string.format("%.2f/%.0f/%.2f", bloom.Intensity, bloom.Size, bloom.Threshold) else "MISSING")
	add("presentation_grade", if grade then string.format("b%.2f c%.2f s%.2f", grade.Brightness, grade.Contrast, grade.Saturation) else "MISSING")
	add("presentation_rays", if rays then string.format("%.2f/%.2f", rays.Intensity, rays.Spread) else "MISSING")
	add("presentation_dof", if dof then string.format("focus %.0f", dof.FocusDistance) else "MISSING")
	add("presentation_clouds", if clouds then string.format("%.2f/%.2f", clouds.Cover, clouds.Density) else "MISSING")
	add("cave_props_folder", if caveProps then "present" else "MISSING")
	add("cave_prop_models", propModels)
	add("cave_prop_meshes", propMeshes)
	add("cave_prop_textured", propTextured)
	add("cave_prop_anchored", propAnchored)
	add("cave_prop_collidable", propCollidable)
	add("cave_prop_prompts", propPrompts)
	add("cave_prop_tagged", propTagged)
	add("cave_prop_unique_asset_ids", uniquePropIds)
	add("cave_prop_size_ok", propSizeOk)
	add("cave_prop_size_sample", propSizeSample)
	add("cave_prop_grounded", propGrounded)
	add("cave_prop_unique_positions", uniquePropPositions)
	add("cave_prop_vein_clearance_min", string.format("%.2f", propVeinClearanceMin))
	check("HiddenGemsWorld after boot", world ~= nil)
	check("world has geometry after boot", worldDescendants >= 10)
	-- 42 in the quarry and islands + 12 atlas + 18 wilds = 72 surface veins, plus 24 in
	-- the Endless Descent (eight floors by three seams) = 96. These numbers follow the
	-- world spec; change them with the world, never to force a pass.
	check("ninety-six veins after boot", veinCount == 96)
	check("the endless descent cuts eight floors", world and world:GetAttribute("DescentFloors") == 8)
	check("the endless descent cuts twenty-four seams", world and world:GetAttribute("DescentVeinCount") == 24)
	check("the endless descent reaches below y=-900", world and world:GetAttribute("DescentDepth") <= -900)
	check("the endless descent is carved dry", descentFolder ~= nil and descentFolder:GetAttribute("Dry") == true)
	check("each expedition adds six veins", atlasVeinCount == 12)
	check("three territories are built", hollow ~= nil and meridian ~= nil and world:GetAttribute("AtlasTerritories") == 3)
	check("five expedition gates are built", gateModels == 5 and gatePrompts == 5 and gateSigns == 5)
	check("every atlas destination has a gate", gateDestinations.quarry == true and gateDestinations.hollow == true and gateDestinations.meridian == true)
	check("two expedition SpawnLocations exist", atlasSpawnCount == 2)
	check("expedition spawns are disabled and only the quarry is active", atlasSpawnDisabled == 2 and enabledSpawnCount == 1)
	check("each territory has an upgrade pad", upgradePads == 3)
	check("hollow has its landmark, pool and solid ceiling", hollowLandmark ~= nil and hollowPool ~= nil and hollowCeiling ~= nil and hollowSolid >= 20)
	check("meridian has its bridge and sealed door", meridianBridge ~= nil and meridianDoor ~= nil and meridianSolid >= 20)
	check("meridian hall has both stairs and a landing", meridianStairParts >= 24 and southStairTop and northStairTop and northStairLanding)
	check("meridian hazard line is below the walkable hall", typeof(meridianHazard) == "number" and meridianHazard <= 19)
	check("meridian overlook has a walk-on entrance", overlookBackWest ~= nil and overlookBackEast ~= nil and overlookBackFull == nil)
	check("quarry and islands keep 42 veins and 42 HP bars", quarryVeinBars == 42 and quarryFullVeins == 42)
	check("every atlas vein has a readable HP bar", hollowVeinBars == 6 and meridianVeinBars == 6)
	check("vein after boot", veins ~= nil)
	check("pickaxe pad after boot", shop ~= nil)
	check("three crew characters after boot", crew ~= nil and crewModels == 3 and crewHumanoids == 3)
	check("crew names are Mica, Bram and Nell", crewNameList == "BramTheForeman, MicaTheMiner, NellTheProspector")
	check("all three crew characters are animated", crewAnimators == 3 and crewAnimations >= 9)
	check("all nine crew animation tracks loaded", crewLoadedTracks == 9)
	check("all three crew characters have nameplates", crewNameplates == 3)
	check("all three crew characters stand on pavement", crewPaved == 3)
	check("crew characters do not overlap cave props", crewPropOverlaps == 0)
	check("crew characters do not overlap solid camp props", crewCampOverlaps == 0)
	check("crew roots are anchored for deterministic patrols", crewAnchoredRoots == 3)
	check("two crew pickaxes and one lantern are held", crewHeldPickaxes == 2 and crewHeldLanterns == 1)
	check("modular quarry layer after boot", quarry ~= nil and mapModels >= 140)
	check("every quarry mesh is textured", mapModels > 0 and mapTextured == mapModels)
	check("every quarry mesh is anchored", mapAnchored == mapModels)
	check("quarry uses all twenty free map models", uniqueMapIds == 20)
		check("forest ring is outside the walls and clear of every cliff AABB", forestModels == 25 and forestOutside == 25 and forestCliffOverlaps == 0)
	check("visible quarry walls are solid", solidWalls >= 20)
	check("tunnel braces and canopy are solid", solidBraces >= 8 and canopySolid)
	check("every vein has a readable HP bar and server HP", veinBars == 96 and fullVeins == 96)
	check("quarry has no stray prompts", mapPrompts == 0)
	check("quarry carries fire and lantern light", mapFires >= 10)
	check("mine gate and tunnel are built", tunnel ~= nil and gate ~= nil)
	check("invisible boundary owns collision", boundaryParts == 6 and boundaryTransparent == 6 and boundaryCollidable == 6 and boundaryAnchored == 6)
	check("south wall opens onto the wilds", boundary ~= nil and boundary:FindFirstChild("SouthBoundaryLeft") ~= nil and boundary:FindFirstChild("SouthBoundaryRight") ~= nil and boundary:FindFirstChild("SouthBoundary") == nil)
	check(
		"Glasswater Archipelago has nine biomes and eighteen island veins",
		wilds ~= nil
			and world:GetAttribute("WildsBiomes") == 9
			and world:GetAttribute("WildsVeinCount") == 18
			and wildsVeins == 18
			and wildsVeinBars == 18
	)
	check("the islands have seven signs, a Wayfarer gate and a cairn", wildsBiomeSigns == 7 and wildsGate ~= nil and wildsCairn ~= nil)
	check(
		"seven land islands, Skyreach, ocean and dock network are built",
		islandCount == 7
			and landIslands == 7
			and skyIsland ~= nil
			and oceanSurface ~= nil
			and math.abs(oceanSurface + 1.5) <= 0.01
			and skyTop == 330
			and worldSize == 3980
			and dockCount == 9
			and outpostCount == 10
	)
	check("ocean has Terrain water at the harbor", oceanWaterVoxels > 0)
	check("island coastlines have rocky headlands", headlandCount >= 40 and beachCollide >= 7)
	check("offshore skerries break the foam ring", skerryCount >= 40)
	check("the lake pond sits in its shore", lakeWater ~= nil and math.abs(lakeWater.Position.Y) <= 1)
	check("Skyreach is an 860-stud island", skyRadius == 430)
	check("the reef boardwalk and dome are built", reefBoardwalk ~= nil and reefDome ~= nil)
	check("seven vehicle blueprints include a four-seat water ferry", vehicleCount == 7 and ferry ~= nil and ferry.mode == "water" and ferry.seats == 4)
		check("original Tideferry mesh loads from its registered asset and is preloaded",
			originalAssetsOk and originalFerry ~= nil and ferryMeshOk and ferryMeshParts == 13
				and garageFerryAssetId == originalFerry.assetId and garageFerryLoaded
	)
	check("ferry assembly probe attaches all 13 non-colliding mesh parts and hides all 10 fallback parts", ferryProbeOk)
	check("the Manta has a high, climbable cruise lane", skyMachine ~= nil and skyMachine.cruiseY >= 390)
	check("the meadow sanctuary has three grazing creatures", meadowHerd == 3)
	check("surface veins are hosted by rock outcrops", veinOutcrops >= 54)
	check("every island has ground detail", groundDetail == 7)
	check("the deep-ocean water column fills the harbor basin", oceanWaterVoxels >= 400)
	check("garage and outposts expose vehicle prompts", garagePrompts >= 6)
	if serverRunning then
		check("live day/night loop advances the clock", cycleAdvance > 0.001)
	else
		skip("live day/night loop advances the clock", "execution task does not run the server loop")
	end
	check(
		"the authored warm presentation is the live lighting owner",
		bloom ~= nil
			and math.abs(bloom.Intensity - 0.75) <= 0.01
			and math.abs(bloom.Size - 30) <= 0.1
			and math.abs(bloom.Threshold - 1.0) <= 0.01
			and grade ~= nil
			and math.abs(grade.Contrast - 0.14) <= 0.01
			and math.abs(grade.Saturation - 0.2) <= 0.01
			and grade.TintColor.R > 0.99
			and grade.TintColor.G > 0.96
			and rays ~= nil
			and math.abs(rays.Intensity - 0.08) <= 0.01
			and dof ~= nil
			and math.abs(dof.FocusDistance - 90) <= 0.1
			and clouds ~= nil
			and math.abs(clouds.Cover - 0.38) <= 0.01
			and math.abs(clouds.Density - 0.42) <= 0.01
	)
	check("fresh server starts in daylight", bootClock >= 6 and bootClock <= 17 and bootBrightness >= 2)
	check("day/night phase and open atmosphere are live", dayPhase ~= nil and atmosphere ~= nil and lighting.FogEnd >= 500)
	check("physical gate opening matches the arch", gateOpening >= 6.4 and gateOpening <= 7.0)
	check("at least one SpawnLocation after boot", spawnsAfter >= 1)
	check("sound asset table loads", soundAssetsOk and soundAssets ~= nil)
	check("prop asset table loads", propAssetsOk and propAssets ~= nil)
	check("CaveProps folder after boot", caveProps ~= nil)
	check("exactly 9 cave props after boot", propModels == 9)
	check("every cave prop has a textured MeshPart", propMeshes == 9 and propTextured == 9)
	check("every cave prop is anchored", propAnchored == 9)
	check("cave props never collide", propCollidable == 0)
	check("cave props have no prompts", propPrompts == 0)
	check("every cave prop carries its CC0 asset id", propTagged == 9)
	check("all five uploaded models are represented", uniquePropIds == 5)
	check("cave prop scale is playable", propSizeOk == 9)
	check("every cave prop sits on the floor", propGrounded == 9)
	check("cave props use nine distinct positions", uniquePropPositions == 9)
	check("cave props keep clear of vein centres", propVeinClearanceMin >= 5)

	local expectedCues = {
		-- One swing, impact and break cue per vein, plus the harbor, expedition and
		-- wilds extras. The 24 Endless Descent veins add one of each (107/108/97).
		-- Keep these in step with the world spec.
		{ name = "swing", cue = "PickaxeSwing", count = 107 },
		{ name = "impact", cue = "PickaxeImpact", count = 108 },
		{ name = "break", cue = "VeinBreak", count = 97 },
		{ name = "purchase", cue = "PadPurchase", count = 3 },
	}
	for _, expected in expectedCues do
		local path = if soundAssetsOk then soundAssets.cue(expected.cue).id else ""
		local actual = soundCounts[path] or 0
		add("sound_" .. expected.name, actual)
		check(string.format("%s cue has exactly %d instances", expected.name, expected.count), actual == expected.count)
	end
	check("exactly 331 positional sound instances", #soundList == 331)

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

	if micaRoot then
		local startPosition = micaRoot.Position
		task.wait(4.8)
		local endPosition = micaRoot.Position
		local moved = (endPosition - startPosition).Magnitude
		add("mica_walk_delta", string.format("%.2f", moved))
		check("Mica walks in the live DataModel", moved >= 0.5)
	end
else
	add("boot_require", "skipped: Boot ModuleScript missing")
end

local ok = #failures == 0
add("skipped_count", #skipped)
if #skipped > 0 then
	add("skipped", table.concat(skipped, " | "))
end
add("ok", ok)
if not ok then
	add("failures", table.concat(failures, " | "))
end

local text = table.concat(report, "\n")
print(text)
return { ok = ok, failures = failures, report = text }
