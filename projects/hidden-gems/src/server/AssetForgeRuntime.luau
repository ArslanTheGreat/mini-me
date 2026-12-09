--!strict
-- v59 runtime asset-forge pass. It does not own mining, rewards, physics or prompts: it
-- tags the existing server-built world with catalog identities, adds a thin catalog ring to
-- every vein and one cosmetic fauna fin. It does not replace the primitive body with the
-- generated mesh; the GLBs are source assets and have no Roblox asset ID yet. Every lookup
-- goes through AssetForgeMap, so this pass and the headless spec agree on runtime identity.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder

local AssetForge = require(Shared:WaitForChild("AssetForge"))
local AssetForgeMap = require(Shared:WaitForChild("AssetForgeMap"))
local WorldPlan = require(Shared:WaitForChild("WorldPlan"))

type Entry = AssetForge.Entry

type Report = {
	catalogCount: number,
	mappedSpecs: number,
	taggedInstances: number,
	unmapped: number,
	untaggedVisuals: number,
	families: { [string]: number },
}

local FORGE_VERSION = 59
local AssetForgeRuntime = {}

local function colour(rgb: { number }, fallback: Color3): Color3
	if #rgb < 3 then
		return fallback
	end
	return Color3.fromRGB(rgb[1], rgb[2], rgb[3])
end

local function tag(instance: Instance, spec: Entry?): boolean
	if not spec then
		return false
	end
	if instance:GetAttribute("ForgeSpecId") == spec.id then
		return false
	end
	instance:SetAttribute("ForgeSpecId", spec.id)
	instance:SetAttribute("ForgeFamily", spec.family)
	instance:SetAttribute("ForgeLabel", spec.name)
	instance:SetAttribute("ForgeHero", spec.hero)
	instance:SetAttribute("ForgeMeshable", spec.mesh.meshable)
	instance:SetAttribute("ForgeRuntimeOwner", spec.runtime)
	instance:SetAttribute("ForgeVersion", FORGE_VERSION)
	return true
end

local function cosmetic_part(
	parent: Instance,
	name: string,
	size: Vector3,
	cf: CFrame,
	color: Color3,
	material: Enum.Material,
	transparency: number
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.CFrame = cf
	item.Color = color
	item.Material = material
	item.Transparency = transparency
	item.Anchored = true
	item.CanCollide = false
	item.CanQuery = false
	item.CanTouch = false
	item.Massless = true
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function add_crystal_detail(model: Model, core: BasePart, spec: Entry): ()
	local primary = colour(spec.mesh.colors[1] or { 122, 220, 190 }, core.Color)
	local accent = colour(spec.mesh.colors[2] or spec.mesh.colors[1] or { 122, 220, 190 }, primary)
	local width = math.max(1.2, spec.mesh.width)
	local depth = math.max(1.2, spec.mesh.depth)

	-- The new gem sheets have different silhouettes: columns, blades, wreaths, fans and
	-- split shards. A generic four-shard fan would contradict them, so the runtime adds
	-- only one thin catalog ring. The authored body stays as built until a Roblox mesh ID
	-- can replace it.
	local base = model:FindFirstChild("Base")
	if base and base:IsA("BasePart") and not model:FindFirstChild("ForgeSpecRing") then
		local ring = cosmetic_part(
			model,
			"ForgeSpecRing",
			Vector3.new(0.12, width + 1.1, depth + 1.1),
			CFrame.new(base.Position + Vector3.new(0, base.Size.Y * 0.5 + 0.06, 0)) * CFrame.Angles(0, 0, math.rad(90)),
			accent,
			Enum.Material.Neon,
			0.45
		)
		ring:SetAttribute("ForgeDetail", true)
	end
	model:SetAttribute("ForgeDetail", "catalog ring only")
	model:SetAttribute("ForgePrimaryColor", string.format("%d,%d,%d", primary.R * 255, primary.G * 255, primary.B * 255))
end

local function add_wildlife_detail(model: Model, spec: Entry): ()
	local body = model.PrimaryPart or model:FindFirstChild("Body")
	if not body or not body:IsA("BasePart") or model:FindFirstChild("ForgeSpecFin") then
		return
	end
	local accent = colour(spec.mesh.colors[2] or spec.mesh.colors[1] or { 210, 255, 244 }, body.Color)
	local size = body.Size
	local fin = cosmetic_part(
		model,
		"ForgeSpecFin",
		Vector3.new(0.08, math.max(0.28, size.Y * 0.42), math.max(0.38, size.Z * 0.3)),
		body.CFrame * CFrame.new(0, size.Y * 0.5, -size.Z * 0.16) * CFrame.Angles(math.rad(-12), 0, 0),
		accent,
		Enum.Material.Neon,
		0.04
	)
	fin:SetAttribute("ForgeDetail", true)
end

local function coverage_string(): string
	local coverage = AssetForge.coverage()
	return string.format(
		"gems=%d creatures=%d characters=%d machines=%d tools=%d places=%d structures=%d cards=%d muses=%d",
		coverage.gems or 0,
		coverage.creatures or 0,
		coverage.characters or 0,
		coverage.machines or 0,
		coverage.tools or 0,
		coverage.places or 0,
		coverage.structures or 0,
		coverage.cards or 0,
		coverage.muses or 0
	)
end

local function problems_string(problems: { string }): string
	if #problems == 0 then
		return ""
	end
	return table.concat(problems, "; ")
end

local function family_string(counts: { [string]: number }): string
	local keys: { string } = {}
	for family in counts do
		table.insert(keys, family)
	end
	table.sort(keys)
	local parts: { string } = {}
	for _, family in keys do
		table.insert(parts, string.format("%s=%d", family, counts[family]))
	end
	return table.concat(parts, ",")
end

function AssetForgeRuntime.tag_tool(tool: Tool): boolean
	local tierId = tool:GetAttribute("PickaxeTierId")
	if type(tierId) == "string" then
		local spec = AssetForgeMap.pickaxe_spec(tierId)
		if spec then
			return tag(tool, spec)
		end
	end
	local toolId = tool:GetAttribute("ToolId")
	if type(toolId) == "string" then
		local spec = AssetForgeMap.tool_spec(toolId)
		if spec then
			return tag(tool, spec)
		end
	end
	return false
end

function AssetForgeRuntime.apply(world: Instance): Report
	local tagged: { [string]: boolean } = {}
	local families: { [string]: number } = {}
	local taggedInstances = 0
	local unmapped = 0

	local function record(spec: Entry?): boolean
		if not spec then
			return false
		end
		tagged[spec.id] = true
		families[spec.family] = (families[spec.family] or 0) + 1
		taggedInstances += 1
		return true
	end

	local function mark(instance: Instance, spec: Entry?): boolean
		if not spec then
			unmapped += 1
			return false
		end
		if tag(instance, spec) then
			record(spec)
		end
		return true
	end

	for _, item in world:GetDescendants() do
		local model = if item:IsA("Model") then item else nil
		local spec: Entry? = nil

		if model and model.Name == "CrystalVein" then
			local core = model:FindFirstChild("Core")
			if core and core:IsA("BasePart") then
				local gemName = core:GetAttribute("AbyssGemName") or core:GetAttribute("MaterialName")
				if type(gemName) == "string" then
					spec = AssetForgeMap.gem_by_name(gemName)
				end
				if not spec then
					spec = AssetForgeMap.gem_by_colour(
						core.Color.R * 255,
						core.Color.G * 255,
						core.Color.B * 255
					)
				end
				if spec then
					if tag(model, spec) then
						record(spec)
					end
					add_crystal_detail(model, core, spec)
				else
					unmapped += 1
				end
			end
		elseif model and model:GetAttribute("Wildlife") == true then
			local speciesId = model:GetAttribute("SpeciesId")
			spec = if type(speciesId) == "string" then AssetForgeMap.creature_spec(speciesId) else nil
			if mark(model, spec) and spec then
				add_wildlife_detail(model, spec)
			end
		elseif model then
			local mythicalId = model:GetAttribute("MythicalId")
			local wayfarerId = model:GetAttribute("WayfarerId")
			local vehicleId = model:GetAttribute("VehicleId")
			local npcRoot = model:FindFirstChild("Root")
			local npcId = if npcRoot then npcRoot:GetAttribute("NpcId") else nil
			local candidate = false

			if type(mythicalId) == "string" then
				candidate = true
				spec = AssetForgeMap.mythical_spec(mythicalId)
			elseif type(wayfarerId) == "string" then
				candidate = true
				spec = AssetForgeMap.wayfarer_spec(wayfarerId)
			elseif type(npcId) == "string" then
				candidate = true
				spec = AssetForgeMap.abyss_npc_spec(npcId)
			elseif type(vehicleId) == "string" and string.sub(model.Name, 1, 8) == "Vehicle_" then
				candidate = true
				spec = AssetForgeMap.vehicle_spec(vehicleId)
			else
				local crew = AssetForgeMap.crew_spec(model.Name)
				local structure = AssetForgeMap.structure_instance_spec(model.Name)
				local place = AssetForgeMap.place_folder_spec(model.Name)
				if crew then
					candidate = true
					spec = crew
				elseif structure then
					candidate = true
					spec = structure
				elseif place then
					candidate = true
					spec = place
				end
			end
			if candidate then
				mark(model, spec)
			end
		else
			local structureSpec = AssetForgeMap.structure_instance_spec(item.Name)
			if structureSpec then
				mark(item, structureSpec)
			end
		end

		-- Folders are not Models. Island, tier and named place folders get their own pass.
		if item:IsA("Folder") then
			local islandId = item:GetAttribute("IslandId")
			local tierId = item:GetAttribute("DeepTier")
			local placeSpec = AssetForgeMap.place_folder_spec(item.Name)
			if type(islandId) == "string" then
				mark(item, AssetForgeMap.island_spec(islandId))
			elseif type(tierId) == "string" then
				mark(item, AssetForgeMap.tier_spec(tierId))
			elseif placeSpec then
				mark(item, placeSpec)
			elseif item.Name == "GlasswaterHub" or item.Name == "AbyssForge" then
				mark(item, AssetForgeMap.place_folder_spec(item.Name))
			end
		end
	end

	-- Tools are not descendants of the world folder. Tag any that already exist; new
	-- tools call tag_tool from their factory or from Boot's give_pickaxe.
	for _, player in game:GetService("Players"):GetPlayers() do
		for _, item in player:GetDescendants() do
			if item:IsA("Tool") then
				if AssetForgeRuntime.tag_tool(item) then
					taggedInstances += 1
					local specId = item:GetAttribute("ForgeSpecId")
					local spec = if type(specId) == "string" then AssetForge.by_id(specId) else nil
					if spec then
						record(spec)
					end
				end
			end
		end
	end

	local mappedSpecs = 0
	for _ in tagged do
		mappedSpecs += 1
	end

	-- Honest coverage: a low candidate-miss count must not hide every model and folder that
	-- has no sheet. Count all visual containers, then keep a short sample for the inspector.
	local untaggedVisuals = 0
	local untaggedSamples: { string } = {}
	for _, item in world:GetDescendants() do
		if item:IsA("Model") or item:IsA("Folder") then
			if item:GetAttribute("ForgeSpecId") == nil then
				untaggedVisuals += 1
				if #untaggedSamples < 12 then
					table.insert(untaggedSamples, item.Name)
				end
			end
		end
	end

	local catalogProblems = AssetForge.validate()
	local planProblems = WorldPlan.validate()
	local meshableCount = 0
	for _, spec in AssetForge.all() do
		if spec.mesh.meshable then
			meshableCount += 1
		end
	end
	world:SetAttribute("ForgeVersion", FORGE_VERSION)
	world:SetAttribute("ForgeAssetCount", AssetForge.count())
	world:SetAttribute("ForgeMappedCount", mappedSpecs)
	world:SetAttribute("ForgeInstanceCount", taggedInstances)
	world:SetAttribute("ForgeUnmappedCount", untaggedVisuals)
	world:SetAttribute("ForgeUntaggedCount", untaggedVisuals)
	world:SetAttribute("ForgeCandidateMisses", unmapped)
	world:SetAttribute("ForgeUnmappedSamples", table.concat(untaggedSamples, ","))
	world:SetAttribute("ForgeCoverage", coverage_string())
	world:SetAttribute("ForgeFamilies", family_string(families))
	world:SetAttribute("ForgePlanProblems", problems_string(planProblems))
	world:SetAttribute("ForgeCatalogProblems", problems_string(catalogProblems))
	world:SetAttribute("ForgeMeshCount", meshableCount)

	if #catalogProblems > 0 then
		warn("[forge] catalog gaps: " .. problems_string(catalogProblems))
	end
	if #planProblems > 0 then
		warn("[forge] world-plan gaps: " .. problems_string(planProblems))
	end
	if unmapped > 0 then
		warn(string.format("[forge] %d recognised runtime instances have no catalog sheet", unmapped))
	end
	if untaggedVisuals > 0 then
		warn(string.format("[forge] %d world models/folders have no catalog tag (sample: %s)", untaggedVisuals, table.concat(untaggedSamples, ",")))
	end

	return {
		catalogCount = AssetForge.count(),
		mappedSpecs = mappedSpecs,
		taggedInstances = taggedInstances,
		unmapped = unmapped,
		untaggedVisuals = untaggedVisuals,
		families = families,
	}
end

return AssetForgeRuntime
