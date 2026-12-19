-- HG_OreDamage: shows the ore damage states from a DamageStage attribute on each node's trigger part.
-- The systems half sets that attribute. If it never appears, this script does nothing.

local folder = workspace:WaitForChild("HG_Ores", 30)
if not folder then return end

local CHUNK_LIFE = 30
local STATE_NAMES = { "State1_Chips", "State2_Bite", "State3_Face" }

local function listOf(model)
	local t = {}
	if model then
		for _, p in ipairs(model:GetDescendants()) do
			if p:IsA("BasePart") then table.insert(t, p) end
		end
	end
	return t
end

local function show(list, on)
	for _, p in ipairs(list) do
		p.Transparency = if on then 0 else 1
		p.CanCollide = false
		p.CanQuery = false
		p.CanTouch = false
	end
end

local function rubbleOf(node)
	local t = {}
	for _, p in ipairs(node:GetChildren()) do
		if p.Name == "Rubble" and p:IsA("BasePart") then table.insert(t, p) end
	end
	return t
end

local function hideChunkAndRubble(node)
	local chunk = node:FindFirstChild("Chunk")
	if chunk and chunk:IsA("BasePart") then
		chunk.Transparency = 1
		chunk.CanCollide = false
		chunk.CanQuery = false
		chunk.Anchored = true
	end
	for _, r in ipairs(rubbleOf(node)) do
		r.Transparency = 1
		r.CanCollide = false
		r.CanQuery = false
		r.Anchored = true
	end
end

local function hideAll(node)
	for _, name in ipairs(STATE_NAMES) do
		show(listOf(node:FindFirstChild(name)), false)
	end
	hideChunkAndRubble(node)
end

local function dropChunk(node)
	local chunk = node:FindFirstChild("Chunk")
	if not (chunk and chunk:IsA("BasePart")) then return end
	local weld = chunk:FindFirstChildOfClass("WeldConstraint")
	if weld then weld:Destroy() end
	chunk.CanCollide = true
	chunk.CanQuery = true
	chunk.Transparency = 0
	chunk.Anchored = false
	chunk.AssemblyAngularVelocity = Vector3.new(1.6, 2.2, 1.1)
	local ray = RaycastParams.new()
	ray.FilterType = Enum.RaycastFilterType.Exclude
	ray.FilterDescendantsInstances = { node }
	ray.IgnoreWater = true
	ray.RespectCanCollide = true
	for i, r in ipairs(rubbleOf(node)) do
		local at = chunk.Position + Vector3.new((i - 2) * 1.2, 0, 1.1)
		local hit = workspace:Raycast(Vector3.new(at.X, chunk.Position.Y + 3, at.Z), Vector3.new(0, -40, 0), ray)
		r.Position = if hit then Vector3.new(at.X, hit.Position.Y + r.Size.Y / 2 + 0.05, at.Z) else at
		r.Anchored = true
		r.CanCollide = true
		r.CanQuery = true
		r.Transparency = 0
	end
	task.delay(CHUNK_LIFE, function()
		if not chunk.Parent then return end
		for i = 1, 10 do
			chunk.Transparency = i / 10
			task.wait(0.15)
		end
		if chunk.Parent then chunk:Destroy() end
	end)
end

local function apply(node, stage)
	for _, name in ipairs(STATE_NAMES) do
		local want = (name == "State1_Chips" and stage == 1) or (name == "State2_Bite" and stage == 2) or (name == "State3_Face" and stage >= 3)
		show(listOf(node:FindFirstChild(name)), want)
	end
	if stage >= 3 then
		local chunk = node:FindFirstChild("Chunk")
		if not (chunk and chunk:IsA("BasePart")) or chunk.Transparency >= 1 then
			dropChunk(node)
		end
	else
		hideChunkAndRubble(node)
	end
end

local function triggerOf(node)
	local trigger = node:FindFirstChild("Trigger")
	if trigger and trigger:IsA("BasePart") then return trigger end
	for _, c in ipairs(node:GetChildren()) do
		if c:IsA("BasePart") and c.Name == node.Name then return c end
	end
	for _, c in ipairs(node:GetChildren()) do
		if c:IsA("BasePart") and not string.find(c.Name, "Crystal", 1, true) then return c end
	end
	return nil
end

local function stageOf(trigger)
	local value = trigger:GetAttribute("DamageStage")
	local raw = if type(value) == "number" or type(value) == "string" then tonumber(value) else nil
	if raw == nil or raw ~= raw or raw == math.huge or raw == -math.huge then
		return 0
	end
	return math.floor(raw)
end

local function watch(node)
	local trigger = triggerOf(node)
	if not trigger then return end
	local function refresh()
		local stage = stageOf(trigger)
		if stage <= 0 then
			hideAll(node)
		else
			apply(node, math.clamp(stage, 1, 3))
		end
	end
	trigger:GetAttributeChangedSignal("DamageStage"):Connect(refresh)
	refresh()
end

local watched = 0
for _, node in ipairs(folder:GetChildren()) do
	if node:IsA("Model") and node:FindFirstChild("State1_Chips") then
		watch(node)
		watched += 1
	end
end
print(string.format("[HG_OreDamage] watching %d ore nodes", watched))
